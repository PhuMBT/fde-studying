"""Các chính sách tưới để đưa vào bộ giả lập so sánh.

Một "policy" là một hàm nhận (now, reading, config, history, tank, forecast) và trả về Decision.
Trong Python hàm là giá trị bình thường, truyền đi được như con trỏ hàm trong C++.
"""

from __future__ import annotations

from datetime import datetime

from .models import Action, Decision, Forecast, PotConfig, PotHistory, Reading, Reason, TankState


def timer_policy(
    now: datetime,
    reading: Reading,
    config: PotConfig,
    history: PotHistory,
    tank: TankState,
    forecast: Forecast,
) -> Decision:
    """Cách tưới hẹn giờ của bộ tưới rẻ tiền: 7:00 sáng mỗi chậu được một liều, không nhìn cảm biến."""
    if now.hour == 7 and now.minute == 0:
        return Decision(Action.WATER, Reason.SCHEDULED, config.dose_ml, "timer")
    return Decision(Action.WAIT, Reason.OUTSIDE_WINDOW, 0, "timer")


def engine_policy(
    now: datetime,
    reading: Reading,
    config: PotConfig,
    history: PotHistory,
    tank: TankState,
    forecast: Forecast,
) -> Decision:
    """Watering Engine của anh (watering/engine.py)."""
    from .engine import decide

    return decide(now, reading, config, history, tank, forecast)


POLICIES = {
    "timer": timer_policy,
    "engine": engine_policy,
}
