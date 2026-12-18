"""Bộ giả lập ban công: 4 chậu cây thật của anh, mỗi chậu một bình 5L và một bơm 12V, thời tiết.

Dùng để test chính sách tưới trước khi có phần cứng, và sau này để test backend.

Chạy:
    uv run python -m watering.simulator --policy timer
    uv run python -m watering.simulator --policy engine     (sau khi viết xong engine.py)
    uv run python -m watering.simulator --policy engine --days 5 --bottle-ml 6000   (thử đi 5 ngày, bình 6L)

Kịch bản mặc định là ĐI VẮNG 3 NGÀY: mỗi chậu một bình 5L riêng, không ai châm nước.

Mô hình (cố ý giữ đơn giản):
- Mỗi chậu có lượng nước "thật" trong đất. Đất mất nước nhanh hơn khi trời nóng và khi có nắng chiếu,
  ban đêm mất rất ít.
- Cảm biến đọc độ ẩm thật cộng thêm nhiễu ngẫu nhiên. Engine CHỈ nhìn thấy số đọc của cảm biến, giống ngoài đời.
- Mỗi bơm có lưu lượng thật khác với giá trị cấu hình (20 ml/s), giống bơm thật lệch nhau 10–20%.
- Tưới quá sức giữ nước của đất thì phần dư chảy ra đĩa hứng (drained_ml).
- Mỗi chậu lấy nước từ bình riêng của nó. Bình còn dưới 100ml thì bơm hút toàn không khí (dry_run). Đây là chuyện phải tránh.
- Có thể giả lập người châm đầy các bình định kỳ lúc 20:00 (--refill-every N); mặc định không ai châm vì đang đi vắng.
- Chậu chưa trồng cây (planted=False) thì bỏ qua: không đọc cảm biến, không tưới.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from .calibration import pct_to_raw
from .models import Action, Decision, Forecast, PotConfig, PotHistory, Reading, TankState

Policy = Callable[[datetime, Reading, PotConfig, PotHistory, TankState, Forecast], Decision]

STEP = timedelta(minutes=10)
BOTTLE_ML = 5000.0             # mỗi chậu một bình 5L; đổi bằng --bottle-ml
PUMP_MIN_INTAKE_ML = 100.0  # dưới mức này bơm hút không khí
FLOAT_LOW_ML = 250.0        # phao trong mỗi bình báo cạn khi còn dưới mức này
PUMP_MAX_SECONDS = 30.0     # chốt an toàn: mỗi lần bơm tối đa 30 giây


@dataclass
class PotPhysics:
    """Trạng thái THẬT của một chậu. Engine không nhìn thấy trực tiếp, chỉ thấy qua cảm biến."""

    config: PotConfig
    soil_capacity_ml: float          # lượng nước tối đa đất giữ được
    water_ml: float                  # lượng nước hiện có trong đất
    base_loss_ml_per_h: float        # tốc độ mất nước nền ban ngày, khi không có nắng chiếu
    sun_hours: Tuple[int, int]       # khung giờ có nắng chiếu trực tiếp
    pump_flow_ml_per_s: float        # lưu lượng THẬT của bơm
    sensor_noise_pct: float = 2.0
    planted: bool = True             # False: chậu trống, tắt kênh
    rain_catch_ml: float = 0.0       # lượng nước mưa hắt vào chậu mỗi trận (≈ 10mm mưa × mặt chậu × 50%)

    @property
    def moisture_pct(self) -> float:
        return 100.0 * self.water_ml / self.soil_capacity_ml

    def add_water(self, ml: float) -> float:
        """Thêm nước vào đất, trả về lượng nước dư chảy ra ngoài."""
        self.water_ml += ml
        overflow = max(0.0, self.water_ml - self.soil_capacity_ml)
        self.water_ml -= overflow
        return overflow


def default_balcony() -> List[PotPhysics]:
    """4 chậu thật trên ban công (theo DESIGN.md mục 1b).

    Lượng nước đất giữ được ≈ 18% thể tích đất. base_loss được chọn sao cho mỗi ngày nắng chậu mất khoảng:
    sử quân tử ~1,1 L, hồng 40cm ~1,0 L, dành dành ~0,5 L, hồng 30cm ~0,4 L.
    Theo docs/discovery.md: cả 4 chậu nắng 6:00–12:00 và bị mưa hắt tới.
    """
    return [
        PotPhysics(PotConfig(1, "sử quân tử", moisture_low=35, dose_ml=500, daily_max_ml=1500, flow_ml_per_s=20.0, rain_exposed=True),
                   soil_capacity_ml=9700, water_ml=6500, base_loss_ml_per_h=46.0, sun_hours=(6, 12), pump_flow_ml_per_s=17.5, rain_catch_ml=450),
        PotPhysics(PotConfig(2, "hoa hồng", moisture_low=40, dose_ml=600, daily_max_ml=1500, flow_ml_per_s=20.0, rain_exposed=True),
                   soil_capacity_ml=11500, water_ml=7500, base_loss_ml_per_h=42.0, sun_hours=(6, 12), pump_flow_ml_per_s=23.0, rain_catch_ml=800),
        PotPhysics(PotConfig(3, "dành dành", moisture_low=45, dose_ml=300, daily_max_ml=900, flow_ml_per_s=20.0, rain_exposed=True),
                   soil_capacity_ml=4900, water_ml=3300, base_loss_ml_per_h=21.0, sun_hours=(6, 12), pump_flow_ml_per_s=20.5, rain_catch_ml=450),
        PotPhysics(PotConfig(4, "hồng (chưa trồng)", moisture_low=40, dose_ml=300, daily_max_ml=600, flow_ml_per_s=20.0, rain_exposed=True),
                   soil_capacity_ml=4900, water_ml=3000, base_loss_ml_per_h=17.0, sun_hours=(6, 12), pump_flow_ml_per_s=18.5, rain_catch_ml=450,
                   planted=False),
    ]


@dataclass(frozen=True)
class DayWeather:
    peak_temp_c: float
    rain: bool
    rain_hour: int
    forecast_rain: bool  # dự báo đúng khoảng 80%


def make_weather(rng: random.Random) -> DayWeather:
    rain = rng.random() < 0.2
    forecast_rain = rain if rng.random() < 0.8 else not rain
    return DayWeather(
        peak_temp_c=rng.uniform(30.0, 37.0),
        rain=rain,
        rain_hour=rng.randint(13, 18),
        forecast_rain=forecast_rain,
    )


def temperature_at(t: datetime, w: DayWeather) -> float:
    low = w.peak_temp_c - 8.0
    hour = t.hour + t.minute / 60.0
    if 6.0 <= hour <= 18.0:
        return low + (w.peak_temp_c - low) * math.sin(math.pi * (hour - 6.0) / 12.0)
    return low


def loss_ml_per_hour(pot: PotPhysics, t: datetime, temp_c: float) -> float:
    rate = pot.base_loss_ml_per_h * (1.0 + 0.04 * (temp_c - 28.0))
    if t.hour < 6 or t.hour >= 19:
        rate *= 0.3  # ban đêm
    elif pot.sun_hours[0] <= t.hour < pot.sun_hours[1]:
        rate *= 2.5  # nắng chiếu trực tiếp
    return max(0.0, rate)


@dataclass
class SimResult:
    rows: List[Dict[str, object]] = field(default_factory=list)
    events: List[Dict[str, object]] = field(default_factory=list)


def simulate(
    policy: Policy,
    days: int = 3,
    seed: int = 42,
    start: datetime = datetime(2027, 1, 4),
    refill_every_days: int = 0,
    pots: Optional[List[PotPhysics]] = None,
    bottle_ml: float = BOTTLE_ML,
) -> SimResult:
    """Chạy giả lập theo từng bước 10 phút. refill_every_days=0 nghĩa là không ai châm nước."""
    rng = random.Random(seed)
    pots = pots if pots is not None else default_balcony()
    pots = [p for p in pots if p.planted]
    tanks: Dict[int, float] = {p.config.pot_id: bottle_ml for p in pots}
    histories: Dict[int, PotHistory] = {p.config.pot_id: PotHistory() for p in pots}
    weather: Dict[date, DayWeather] = {}
    result = SimResult()

    t = start
    end = start + timedelta(days=days)
    while t < end:
        today = t.date()
        if today not in weather:
            weather[today] = make_weather(rng)
        w = weather[today]
        day_index = (today - start.date()).days

        # Sang ngày mới thì đặt lại lượng tưới trong ngày
        if t.hour == 0 and t.minute == 0:
            histories = {pid: PotHistory(h.last_watered_at, 0.0) for pid, h in histories.items()}

        # Có người châm đầy bình
        if refill_every_days and day_index > 0 and day_index % refill_every_days == 0 and t.hour == 20 and t.minute == 0:
            result.events.append({"timestamp": t.isoformat(), "event": "REFILL", "bottles_before_ml": {k: round(v) for k, v in tanks.items()}})
            tanks = {k: bottle_ml for k in tanks}

        temp_c = temperature_at(t, w)
        raining_now = w.rain and t.hour == w.rain_hour and t.minute == 0

        for pot in pots:
            cfg = pot.config
            tank_ml = tanks[cfg.pot_id]
            # 1. Vật lý: đất mất nước, mưa hắt vào
            pot.water_ml = max(0.0, pot.water_ml - loss_ml_per_hour(pot, t, temp_c) * STEP.total_seconds() / 3600.0)
            drained = 0.0
            if raining_now and cfg.rain_exposed:
                drained += pot.add_water(pot.rain_catch_ml)

            # 2. Cảm biến đọc (có nhiễu)
            sensed = max(0.0, min(100.0, pot.moisture_pct + rng.gauss(0.0, pot.sensor_noise_pct)))
            reading = Reading(cfg.pot_id, t, round(sensed, 1))
            tank_state = TankState(round(tank_ml, 1), tank_ml < FLOAT_LOW_ML)

            # 3. Chính sách ra quyết định
            decision = policy(t, reading, cfg, histories[cfg.pot_id], tank_state, Forecast(w.forecast_rain))

            # 4. Bơm, với chốt an toàn 30 giây
            delivered = 0.0
            dry_run = False
            if decision.action == Action.WATER and decision.dose_ml > 0:
                seconds = min(decision.dose_ml / cfg.flow_ml_per_s, PUMP_MAX_SECONDS)
                wanted = seconds * pot.pump_flow_ml_per_s
                delivered = min(wanted, max(0.0, tank_ml - PUMP_MIN_INTAKE_ML))
                dry_run = delivered < wanted
                tank_ml -= delivered
                tanks[cfg.pot_id] = tank_ml
                drained += pot.add_water(delivered)
                prev = histories[cfg.pot_id]
                histories[cfg.pot_id] = PotHistory(t, prev.watered_today_ml + delivered)
                if dry_run:
                    result.events.append({"timestamp": t.isoformat(), "event": "DRY_RUN", "pot_id": cfg.pot_id})

            result.rows.append({
                "timestamp": t.isoformat(),
                "pot_id": cfg.pot_id,
                "plant": cfg.plant,
                "temp_c": round(temp_c, 1),
                "true_moisture_pct": round(pot.moisture_pct, 1),
                "sensor_moisture_pct": reading.moisture_pct,
                "sensor_raw": pct_to_raw(reading.moisture_pct),
                "moisture_low": cfg.moisture_low,
                "tank_ml": round(tank_ml, 1),
                "forecast_rain": w.forecast_rain,
                "raining": raining_now and cfg.rain_exposed,
                "action": decision.action.value,
                "reason": decision.reason.value,
                "requested_ml": decision.dose_ml,
                "delivered_ml": round(delivered, 1),
                "drained_ml": round(drained, 1),
                "dry_run": dry_run,
                "rules_version": decision.rules_version,
            })
        t += STEP

    return result


def summarize(result: SimResult) -> List[Dict[str, object]]:
    """Mỗi chậu một dòng: tổng nước tưới, nước dư, % thời gian đất khô hơn ngưỡng, số lần bơm chạy khô."""
    by_pot: Dict[int, List[Dict[str, object]]] = {}
    for row in result.rows:
        by_pot.setdefault(int(row["pot_id"]), []).append(row)

    summary = []
    for pot_id, rows in sorted(by_pot.items()):
        n = len(rows)
        too_dry = sum(1 for r in rows if float(r["true_moisture_pct"]) < float(r["moisture_low"]))
        summary.append({
            "pot_id": pot_id,
            "plant": rows[0]["plant"],
            "waterings": sum(1 for r in rows if float(r["delivered_ml"]) > 0),
            "delivered_ml": round(sum(float(r["delivered_ml"]) for r in rows)),
            "drained_ml": round(sum(float(r["drained_ml"]) for r in rows)),
            "pct_time_too_dry": round(100.0 * too_dry / n, 1),
            "dry_runs": sum(1 for r in rows if r["dry_run"]),
        })
    return summary


def write_csv(rows: List[Dict[str, object]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main(argv: Optional[List[str]] = None) -> int:
    from .policies import POLICIES

    parser = argparse.ArgumentParser(description="Giả lập hệ thống tưới 4 chậu ban công")
    parser.add_argument("--policy", choices=sorted(POLICIES), default="timer")
    parser.add_argument("--days", type=int, default=3)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--bottle-ml", type=float, default=BOTTLE_ML, help="dung tích bình của mỗi chậu (ml), mặc định 5000")
    parser.add_argument("--refill-every", type=int, default=0, help="châm đầy bình sau mỗi N ngày (0 = không châm)")
    parser.add_argument("--out", type=Path, default=None, help="file CSV đầu ra (mặc định data/sim_<policy>.csv)")
    args = parser.parse_args(argv)

    try:
        result = simulate(
            POLICIES[args.policy],
            days=args.days,
            seed=args.seed,
            refill_every_days=args.refill_every,
            bottle_ml=args.bottle_ml,
        )
    except NotImplementedError as exc:
        print(f"Chưa chạy được policy '{args.policy}': {exc}", file=sys.stderr)
        return 1

    out = args.out or Path("data") / f"sim_{args.policy}.csv"
    write_csv(result.rows, out)

    print(f"Policy: {args.policy} · mỗi chậu 1 bình {args.bottle_ml / 1000:g}L · {args.days} ngày · seed {args.seed} · {len(result.rows)} dòng → {out}\n")
    header = f"{'Chậu':<16}{'Số lần':>8}{'Tưới (ml)':>11}{'Dư (ml)':>9}{'% khô':>8}{'Chạy khô':>10}"
    print(header)
    print("-" * len(header))
    for s in summarize(result):
        label = f"{s['pot_id']}. {s['plant']}"
        print(f"{label:<16}{s['waterings']:>8}{s['delivered_ml']:>11}{s['drained_ml']:>9}{s['pct_time_too_dry']:>8}{s['dry_runs']:>10}")
    refills = sum(1 for e in result.events if e["event"] == "REFILL")
    tank_low = sum(1 for r in result.rows if r["reason"] == "TANK_LOW")
    last = {int(r["pot_id"]): float(r["tank_ml"]) for r in result.rows}
    left = " · ".join(f"chậu {k}: {v / 1000:.1f}L" for k, v in sorted(last.items()))
    print(f"\nNước còn trong bình: {left}")
    print(f"Số lần châm bình: {refills} · số lần bị chặn vì bình cạn (TANK_LOW): {tank_low}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
