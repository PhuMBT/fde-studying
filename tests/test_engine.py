"""Acceptance criteria của Watering Engine, viết thành code.

Mỗi test là một kịch bản Given / When / Then. Anh viết engine.py cho đến khi tất cả chuyển sang xanh:
    uv run pytest tests/test_engine.py -v
"""

from datetime import datetime, timedelta

from watering.engine import RULES_VERSION, decide
from watering.models import Action, Forecast, PotConfig, PotHistory, Reading, Reason, TankState

MORNING = datetime(2027, 1, 4, 6, 30)  # nằm trong khung giờ 6–8h


def run(
    moisture=20.0,
    now=MORNING,
    tank_ml=4000.0,
    float_low=False,
    last_watered_at=None,
    watered_today_ml=0.0,
    rain=False,
    **config_overrides,
):
    """Given: một chậu húng quế với cấu hình mặc định, ghi đè được từng thông số. When: gọi decide()."""
    config = PotConfig(pot_id=1, plant="húng quế", **config_overrides)
    return decide(
        now=now,
        reading=Reading(pot_id=1, at=now, moisture_pct=moisture),
        config=config,
        history=PotHistory(last_watered_at=last_watered_at, watered_today_ml=watered_today_ml),
        tank=TankState(water_ml=tank_ml, float_low=float_low),
        forecast=Forecast(rain_expected=rain),
    )


# --- Rule 7 và 8: trường hợp bình thường -------------------------------------

def test_dat_kho_trong_khung_gio_thi_tuoi():
    d = run(moisture=20.0)
    assert d.action == Action.WATER
    assert d.reason == Reason.MOISTURE_LOW
    assert d.dose_ml == 80
    assert d.rules_version == RULES_VERSION


def test_lieu_tuoi_lay_tu_cau_hinh_chau():
    assert run(moisture=20.0, dose_ml=120).dose_ml == 120


def test_dat_du_am_thi_cho():
    d = run(moisture=50.0)
    assert d.action == Action.WAIT
    assert d.reason == Reason.MOISTURE_OK
    assert d.dose_ml == 0
    assert d.rules_version == RULES_VERSION


def test_bang_nguong_thi_khong_tuoi():
    assert run(moisture=35.0).reason == Reason.MOISTURE_OK
    assert run(moisture=34.9).reason == Reason.MOISTURE_LOW


# --- Rule 1: bình nước --------------------------------------------------------

def test_phao_bao_can_thi_khong_tuoi():
    d = run(float_low=True)
    assert d.action == Action.SKIP
    assert d.reason == Reason.TANK_LOW
    assert d.dose_ml == 0


def test_binh_duoi_muc_toi_thieu_thi_khong_tuoi():
    assert run(tank_ml=299.0).reason == Reason.TANK_LOW
    assert run(tank_ml=300.0).reason == Reason.MOISTURE_LOW


# --- Rule 2: cảm biến hỏng ----------------------------------------------------

def test_cam_bien_bao_0_hoac_100_la_hong():
    for bad in (0.0, 100.0):
        d = run(moisture=bad)
        assert d.action == Action.SKIP
        assert d.reason == Reason.SENSOR_FAULT


def test_cam_bien_o_bien_1_va_99_van_hop_le():
    assert run(moisture=1.0).reason == Reason.MOISTURE_LOW
    assert run(moisture=99.0).reason == Reason.MOISTURE_OK


# --- Rule 3: khung giờ tưới ---------------------------------------------------

def test_ngoai_khung_gio_thi_cho():
    noon = datetime(2027, 1, 4, 12, 0)
    d = run(now=noon)
    assert d.action == Action.WAIT
    assert d.reason == Reason.OUTSIDE_WINDOW


def test_gio_ket_thuc_khong_tinh_gio_bat_dau_co_tinh():
    assert run(now=datetime(2027, 1, 4, 8, 0)).reason == Reason.OUTSIDE_WINDOW
    assert run(now=datetime(2027, 1, 4, 7, 59)).reason == Reason.MOISTURE_LOW
    assert run(now=datetime(2027, 1, 4, 17, 0)).reason == Reason.MOISTURE_LOW


def test_khung_gio_lay_tu_cau_hinh():
    noon = datetime(2027, 1, 4, 12, 0)
    assert run(now=noon, watering_windows=((11, 13),)).reason == Reason.MOISTURE_LOW


# --- Rule 4: chờ nước thấm ----------------------------------------------------

def test_vua_tuoi_xong_thi_cho_nuoc_tham():
    d = run(last_watered_at=MORNING - timedelta(minutes=20))
    assert d.action == Action.WAIT
    assert d.reason == Reason.SOAKING


def test_du_thoi_gian_tham_thi_duoc_tuoi_tiep():
    assert run(last_watered_at=MORNING - timedelta(minutes=45)).reason == Reason.MOISTURE_LOW


# --- Rule 5: giới hạn trong ngày ---------------------------------------------

def test_vuot_gioi_han_trong_ngay_thi_khong_tuoi():
    # 240 + 80 = 320 > 300
    d = run(watered_today_ml=240.0)
    assert d.action == Action.SKIP
    assert d.reason == Reason.DAILY_MAX


def test_vua_du_gioi_han_trong_ngay_van_tuoi():
    # 220 + 80 = 300, không vượt quá 300
    assert run(watered_today_ml=220.0).reason == Reason.MOISTURE_LOW


# --- Rule 6: dự báo mưa -------------------------------------------------------

def test_sap_mua_va_chau_bi_mua_hat_thi_khong_tuoi():
    d = run(rain=True, rain_exposed=True)
    assert d.action == Action.SKIP
    assert d.reason == Reason.RAIN_FORECAST


def test_sap_mua_nhung_chau_co_mai_che_thi_van_tuoi():
    assert run(rain=True, rain_exposed=False).reason == Reason.MOISTURE_LOW


# --- Thứ tự ưu tiên của các knock-out rule -----------------------------------

def test_binh_can_duoc_xet_truoc_khung_gio():
    assert run(now=datetime(2027, 1, 4, 12, 0), float_low=True).reason == Reason.TANK_LOW


def test_cam_bien_hong_duoc_xet_truoc_khung_gio():
    assert run(now=datetime(2027, 1, 4, 12, 0), moisture=0.0).reason == Reason.SENSOR_FAULT


def test_cho_tham_duoc_xet_truoc_gioi_han_ngay():
    d = run(last_watered_at=MORNING - timedelta(minutes=10), watered_today_ml=290.0)
    assert d.reason == Reason.SOAKING
