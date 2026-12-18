# Tuần 1: Discovery, đặt hàng, Python cấp tốc

**Đích đến cuối tuần:** `uv run pytest` xanh toàn bộ (25 test), và anh giải thích được bằng số liệu vì sao Watering Engine tốt hơn cách tưới hẹn giờ.

## Trong repo đã có sẵn gì

| File | Trạng thái | Ghi chú |
|---|---|---|
| `src/watering/models.py` | ✅ Có sẵn | Các kiểu dữ liệu: cấu hình chậu, số đọc cảm biến, quyết định, reason code |
| `src/watering/simulator.py` | ✅ Có sẵn | Giả lập 4 chậu thật (sử quân tử, 2 hồng, dành dành), bình nước, bơm lệch lưu lượng, thời tiết. **Đọc kỹ file này để học Python** |
| `src/watering/policies.py` | ✅ Có sẵn | Chính sách hẹn giờ (7:00 mỗi chậu một liều) để làm mốc so sánh |
| `src/watering/calibration.py` | ✅ Có sẵn | Quy đổi giữa giá trị ADC thô và % độ ẩm |
| `src/watering/engine.py` | ✍️ **Anh tự viết** | Đã có spec ngay trong file |
| `tests/test_engine.py` | ✅ Có sẵn | 20 acceptance criteria dạng Given/When/Then, **hiện đang đỏ** |
| `tests/test_simulator.py` | ✅ Có sẵn | 5 test, đang xanh |

Engine để anh tự viết là có chủ đích: test đóng vai acceptance criteria, anh code cho đến khi test xanh. Đây là cách làm TDD, và với một BA thì đây là cách nhanh nhất để quen tay code.

---

## Cài đặt (tối 1, khoảng 20 phút)

Cài `uv` (công cụ quản lý Python và thư viện), chọn một trong hai cách:

```bash
brew install uv
```

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Sau đó, trong thư mục repo:

```bash
uv sync
```

`uv sync` sẽ tự tải Python 3.12 (theo file `.python-version`) và cài pytest, pandas, ipykernel.

```bash
uv run pytest
```

Lần đầu chạy sẽ thấy **20 failed, 5 passed**. Như vậy là đúng.

```bash
uv run python -m watering.simulator --policy timer
```

Lệnh này giả lập 3 ngày vắng nhà (mỗi chậu một bình 5L, không ai châm nước), in bảng tổng kết và lưu file `data/sim_timer.csv`.

Cài thêm cho VS Code: extension **Python** và **Jupyter** (của Microsoft). Từ Tuần 2 thêm **PlatformIO**.

---

## Lịch 7 tối

### Tối 1: Discovery và đặt hàng
- [ ] Điền [docs/discovery.md](docs/discovery.md), làm như đang phỏng vấn khách hàng nhưng khách là chính anh
- [ ] Đặt hàng Shopee theo danh sách linh kiện (BOM) trong [DESIGN.md](DESIGN.md)
- [ ] Cài đặt theo hướng dẫn ở trên, chạy được bộ giả lập
- [ ] Ghi dòng đầu tiên vào [LOG.md](LOG.md), commit

### Tối 2: Python cho người biết C++
- [ ] Đọc `models.py` rồi `simulator.py` từ trên xuống. Gặp cú pháp lạ thì ghi lại và tra cứu
- [ ] Những điểm khác C++ cần nắm: `list`/`dict`/`set`, comprehension, `for ... in`, tham số mặc định và tham số có tên (keyword argument), `@dataclass`, `Enum`, hàm là giá trị truyền đi được, `with open(...)`
- [ ] Làm 8–10 bài trên exercism.org (track Python)

### Tối 3: pandas, làm lại những thao tác SQL quen thuộc
Mở một notebook (`analysis/week1.ipynb`), đọc `data/sim_timer.csv`, rồi trả lời các câu dưới đây. **Viết câu SQL trước, sau đó dịch sang pandas:**

| Câu hỏi | SQL | pandas |
|---|---|---|
| Mỗi chậu tổng cộng được tưới bao nhiêu ml? | `GROUP BY pot_id` | `groupby("pot_id")["delivered_ml"].sum()` |
| Độ ẩm trung bình theo giờ trong ngày của từng chậu? | `GROUP BY pot_id, HOUR(ts)` | `.dt.hour`, `groupby([...])` |
| Mỗi ngày bình tụt bao nhiêu ml? | `LAG()` / window function | `.diff()`, `resample("D")` |
| Cảm biến lệch so với độ ẩm thật bao nhiêu? | `AVG(ABS(a-b))` | `(a - b).abs().mean()` |
| Thời điểm đầu tiên mỗi chậu khô hơn ngưỡng? | `MIN(ts) WHERE ...` | lọc rồi `groupby().first()` |

### Tối 4–5: Viết Watering Engine
- [ ] Đọc spec trong `src/watering/engine.py` và các test trong `tests/test_engine.py`
- [ ] Mỗi lần làm cho một nhóm test xanh, chạy `uv run pytest tests/test_engine.py -v`
- [ ] **Tự gõ code.** Kẹt quá 20 phút mới hỏi AI, và chỉ hỏi gợi ý, không xin lời giải
- [ ] Xanh hết rồi thì refactor cho dễ đọc, chạy lại test

### Tối 6: So sánh hai chính sách, như phân tích champion và challenger
```bash
uv run python -m watering.simulator --policy engine
```
- [ ] So sánh bảng tổng kết của `timer` và `engine`: lượng nước dùng, % thời gian đất khô, số lần bơm chạy khô
- [ ] Chạy thêm vài seed khác (`--seed 1`, `--seed 2`...) và thử không châm bình (`--refill-every 0`)
- [ ] **Câu hỏi phân tích:** dù đã có engine, sẽ có chậu vẫn khô khá nhiều. Vì sao? Do ngưỡng, liều tưới, khung giờ, hay do bơm lệch lưu lượng? Tìm nguyên nhân bằng số liệu, đề xuất cấu hình mới, chạy lại để chứng minh
- [ ] **Change request cho spec v0.1.0:** kịch bản 3 ngày chưa thấy rõ, nhưng chạy dài ngày (`--days 14 --refill-every 2`) thì cả 3 chậu khô khoảng 64% thời gian dù bình luôn còn nước. Gợi ý: đếm cột `reason` trong khung giờ tưới. Rule nào chặn nhiều nhất? Mưa thường đến lúc mấy giờ, so với khung tưới buổi sáng? Dự báo sai thì sao? Thêm nữa: rule 1 chỉ đòi bình còn 300ml, có đủ cho liều 600ml không?
  → Viết lại rule cho hợp lý (viết test trước), tăng `RULES_VERSION` lên `0.2.0`, rồi chứng minh bằng số liệu giả lập trước và sau khi sửa
- [ ] Viết kết luận 5–10 dòng vào LOG.md, giống một bản đề xuất cho khách hàng

### Tối 7: Tự viết test và thêm rule mới
- [ ] Thêm một rule mới theo cách **viết test trước**. Ví dụ: `HEATWAVE`, khi nhiệt độ trên 35°C thì liều tưới tăng 25%. Rule này cần đưa nhiệt độ vào đầu vào của engine; anh tự quyết thiết kế và tăng `RULES_VERSION`
- [ ] Commit, push lên GitHub
- [ ] Tổng kết tuần trong LOG.md: đã làm được gì, còn yếu chỗ nào, tuần sau cần gì

---

## Mẹo
- Dùng `uv run pytest -x` để dừng ngay ở test đỏ đầu tiên; `uv run pytest -k soaking` để chỉ chạy các test có chữ "soaking"
- Muốn in giá trị ra khi debug thì dùng `print()`, chạy kèm `uv run pytest -s` để thấy output
- Đừng sửa test cho xanh. Nếu thấy spec sai, sửa spec trước rồi mới sửa test, giống quy trình change request
