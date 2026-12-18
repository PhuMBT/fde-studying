"""Quy đổi giữa giá trị thô (ADC 0–4095 của ESP32) và % độ ẩm.

Cảm biến điện dung cho giá trị thô CAO khi đất KHÔ và THẤP khi đất ƯỚT.
`dry_raw` và `wet_raw` là hai số đo khi hiệu chỉnh: cảm biến để ngoài không khí và cảm biến nhúng trong nước.
"""

from __future__ import annotations

DEFAULT_DRY_RAW = 3200
DEFAULT_WET_RAW = 1300


def raw_to_pct(raw: int, dry_raw: int = DEFAULT_DRY_RAW, wet_raw: int = DEFAULT_WET_RAW) -> float:
    pct = 100.0 * (dry_raw - raw) / (dry_raw - wet_raw)
    return max(0.0, min(100.0, pct))


def pct_to_raw(pct: float, dry_raw: int = DEFAULT_DRY_RAW, wet_raw: int = DEFAULT_WET_RAW) -> int:
    return round(dry_raw - (dry_raw - wet_raw) * pct / 100.0)
