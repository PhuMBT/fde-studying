# fde-studying

Lộ trình 8 tuần tự học Forward Deployed Engineer, từ nền tảng BA ngân hàng.

Bài toán thực hành: **hệ thống tưới tự động cho 4 chậu cây ban công** (chạy khi vắng nhà 3 ngày: ESP32 chạy ắc quy, 4 bình 5L, cảnh báo Telegram; sau đó thêm backend và trợ lý AI).

- [PLAN.md](PLAN.md): kế hoạch học theo tuần
- [DESIGN.md](DESIGN.md): thiết kế hệ thống, linh kiện, logic tưới
- [WEEK1.md](WEEK1.md): hướng dẫn Tuần 1 (bắt đầu từ đây)
- [LOG.md](LOG.md): nhật ký học

## Chạy nhanh

```bash
uv sync
uv run pytest
uv run python -m watering.simulator --policy timer
```
