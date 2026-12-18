"""Test cho bộ giả lập. Các test này phải xanh ngay từ đầu."""

from watering.models import Action, Decision, Reason
from watering.policies import timer_policy
from watering.simulator import PUMP_MAX_SECONDS, TANK_CAPACITY_ML, default_balcony, simulate, summarize


def greedy_policy(now, reading, config, history, tank, forecast):
    """Chính sách tệ nhất có thể: lúc nào cũng đòi bơm thật nhiều nước."""
    return Decision(Action.WATER, Reason.MOISTURE_LOW, 10_000, "greedy")


def test_cung_seed_thi_ket_qua_giong_het():
    a = simulate(timer_policy, days=3, seed=7)
    b = simulate(timer_policy, days=3, seed=7)
    assert summarize(a) == summarize(b)


def test_so_dong_dung_bang_so_buoc_nhan_so_chau_da_trong():
    planted = sum(1 for p in default_balcony() if p.planted)
    result = simulate(timer_policy, days=2)
    assert len(result.rows) == 2 * 24 * 6 * planted


def test_chau_trong_khong_duoc_tuoi():
    result = simulate(greedy_policy, days=1)
    assert all(row["pot_id"] != 4 for row in result.rows)


def test_do_am_va_binh_nuoc_luon_hop_le():
    result = simulate(greedy_policy, days=3, tank_capacity_ml=TANK_CAPACITY_ML)
    for row in result.rows:
        assert 0.0 <= row["true_moisture_pct"] <= 100.0
        assert 0.0 <= row["sensor_moisture_pct"] <= 100.0
        assert 0.0 <= row["tank_ml"] <= TANK_CAPACITY_ML


def test_moi_lan_bom_khong_qua_30_giay():
    result = simulate(greedy_policy, days=1)
    max_flow = max(p.pump_flow_ml_per_s for p in default_balcony())
    for row in result.rows:
        assert row["delivered_ml"] <= PUMP_MAX_SECONDS * max_flow + 0.1


def test_binh_5_lit_khong_ai_cham_thi_bom_hen_gio_se_chay_kho():
    result = simulate(timer_policy, days=10, refill_every_days=0, tank_capacity_ml=5000)
    assert any(row["dry_run"] for row in result.rows)
