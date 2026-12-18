"""Watering Engine: PHẦN NÀY ANH TỰ VIẾT (Tuần 1, tối 4–5).

Cách làm giống Decision Engine: một chuỗi knock-out rule chạy theo THỨ TỰ CỐ ĐỊNH.
Rule nào khớp trước thì trả về ngay, các rule sau không xét nữa.

Spec (đây cũng là acceptance criteria, được viết thành code trong tests/test_engine.py):

  Thứ tự | Điều kiện                                                  | Kết quả
  -------+------------------------------------------------------------+---------------------------
    1    | phao báo cạn HOẶC nước trong bình < MIN_TANK_ML              | SKIP  / TANK_LOW
    2    | độ ẩm đọc được < SENSOR_MIN_PCT HOẶC > SENSOR_MAX_PCT         | SKIP  / SENSOR_FAULT
    3    | giờ hiện tại không nằm trong watering_windows nào            | WAIT  / OUTSIDE_WINDOW
    4    | lần tưới gần nhất cách đây CHƯA ĐỦ soak_minutes phút         | WAIT  / SOAKING
    5    | watered_today_ml + dose_ml > daily_max_ml                  | SKIP  / DAILY_MAX
    6    | dự báo có mưa VÀ chậu bị mưa hắt tới (rain_exposed)          | SKIP  / RAIN_FORECAST
    7    | độ ẩm < moisture_low (bằng ngưỡng thì KHÔNG tưới)            | WATER / MOISTURE_LOW, dose_ml = config.dose_ml
    8    | còn lại                                                    | WAIT  / MOISTURE_OK

  - dose_ml bằng 0 với mọi kết quả không phải WATER.
  - Mọi Decision trả về đều có rules_version = RULES_VERSION.

Gợi ý:
  - So sánh thời gian: `now - history.last_watered_at` cho ra `timedelta`; dùng `timedelta(minutes=...)` để so sánh.
  - Kiểm tra khung giờ: `any(start <= now.hour < end for start, end in config.watering_windows)`.
  - Có thể viết một hàm nhỏ `_decision(action, reason, dose=0)` để khỏi lặp lại `rules_version`.

Chạy test:  uv run pytest tests/test_engine.py -v
"""

from __future__ import annotations

from datetime import datetime, timedelta  # noqa: F401  (anh sẽ cần timedelta)

from .models import Action, Decision, Forecast, PotConfig, PotHistory, Reading, Reason, TankState  # noqa: F401

RULES_VERSION = "0.1.0"
MIN_TANK_ML = 300       # để dư một khoảng an toàn trước khi bơm hút phải không khí
SENSOR_MIN_PCT = 1.0
SENSOR_MAX_PCT = 99.0


def decide(
    now: datetime,
    reading: Reading,
    config: PotConfig,
    history: PotHistory,
    tank: TankState,
    forecast: Forecast,
) -> Decision:
    raise NotImplementedError(
        "Tuần 1: anh tự viết hàm này. Chạy `uv run pytest tests/test_engine.py -v` để xem các tiêu chí cần đạt."
    )
