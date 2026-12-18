"""Kiểu dữ liệu dùng chung cho Watering Engine và bộ giả lập.

Ghi chú cho người biết C++:
- `@dataclass` tương tự một struct: Python tự sinh constructor, so sánh `==` và `repr`.
- `frozen=True` giống `const`: tạo xong thì không sửa được nữa.
- Kiểu dữ liệu chỉ là gợi ý (type hint), Python không kiểm tra lúc chạy.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional, Tuple


class Action(str, Enum):
    WATER = "WATER"  # bơm một liều
    WAIT = "WAIT"    # chưa làm gì, lần đọc sau xét lại
    SKIP = "SKIP"    # bị chặn bởi knock-out rule


class Reason(str, Enum):
    # Reason codes, giống reason code trong Decision Engine
    TANK_LOW = "TANK_LOW"
    SENSOR_FAULT = "SENSOR_FAULT"
    OUTSIDE_WINDOW = "OUTSIDE_WINDOW"
    SOAKING = "SOAKING"
    DAILY_MAX = "DAILY_MAX"
    RAIN_FORECAST = "RAIN_FORECAST"
    MOISTURE_LOW = "MOISTURE_LOW"
    MOISTURE_OK = "MOISTURE_OK"
    SCHEDULED = "SCHEDULED"  # chỉ dùng cho chính sách hẹn giờ (timer) để so sánh


@dataclass(frozen=True)
class PotConfig:
    """Cấu hình của một chậu, tương tự product parameter của một sản phẩm vay."""

    pot_id: int
    plant: str
    moisture_low: float = 35.0  # % độ ẩm; THẤP HƠN mức này mới tưới
    dose_ml: int = 80           # lượng nước mỗi lần tưới
    daily_max_ml: int = 300     # tổng lượng tưới tối đa trong một ngày
    soak_minutes: int = 45      # chờ nước thấm sau mỗi lần tưới
    rain_exposed: bool = False  # chậu có bị mưa hắt tới không
    # Các khung giờ được tưới: (giờ bắt đầu tính cả, giờ kết thúc không tính)
    # ((6, 8), (17, 19)) nghĩa là 6:00–7:59 và 17:00–18:59
    watering_windows: Tuple[Tuple[int, int], ...] = ((6, 8), (17, 19))
    flow_ml_per_s: float = 2.7  # lưu lượng bơm ĐÃ HIỆU CHỈNH, dùng để đổi ml ra số giây bơm


@dataclass(frozen=True)
class Reading:
    """Một lần đọc cảm biến (đã quy đổi ra %)."""

    pot_id: int
    at: datetime
    moisture_pct: float


@dataclass(frozen=True)
class TankState:
    water_ml: float   # đo bằng loadcell
    float_low: bool   # True nghĩa là phao báo cạn


@dataclass(frozen=True)
class PotHistory:
    last_watered_at: Optional[datetime] = None
    watered_today_ml: float = 0.0


@dataclass(frozen=True)
class Forecast:
    rain_expected: bool = False


@dataclass(frozen=True)
class Decision:
    action: Action
    reason: Reason
    dose_ml: int = 0         # chỉ lớn hơn 0 khi action là WATER
    rules_version: str = ""  # để ghi audit trail
