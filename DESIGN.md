# Thiết kế: Hệ thống tưới tự động cho chậu cây ban công

**Đã chốt (2026-12-18):** 4 chậu cây. **Giả định (sửa lại nếu khác):** nguồn nước là 1 bình 5 lít, có ổ điện và Wi-Fi ở ban công, ban công có mái che một phần. Linh kiện mua trên Shopee.

---

## 1. Discovery: làm như đang ngồi với khách hàng

Trước khi mua linh kiện, anh tự trả lời các câu sau. Đây chính là bước discovery của một FDE:

| Câu hỏi | Vì sao quan trọng |
|---|---|
| Có bao nhiêu chậu, loại cây gì, chậu to cỡ nào? | Quyết định số kênh bơm và lượng nước mỗi lần tưới |
| Nắng chiếu mấy tiếng, vào buổi sáng hay chiều? | Tốc độ đất khô, và có cần chống nắng cho hộp điện không |
| Mưa có hắt vào chậu hoặc vào hộp điện không? | Có cần đọc dự báo thời tiết không, mức chống nước cần thiết |
| Anh đi vắng lâu nhất bao nhiêu ngày? | **Bình 5 lít có đủ không**, xem phép tính bên dưới |
| Bình đặt cao hơn hay thấp hơn chậu? | Rủi ro **nước tự chảy theo hiện tượng siphon** sau khi bơm đã tắt |
| Chậu có lỗ thoát nước, có đĩa hứng không? | Tưới dư có làm tràn ra sàn, ảnh hưởng hàng xóm tầng dưới không |
| Ổ điện cách chậu bao xa? | Chiều dài dây và ống, vị trí đặt hộp điện |

### Bình 5 lít đủ dùng bao lâu?

Giả sử 4 chậu cỡ vừa, mỗi chậu cần 150–250 ml/ngày (mùa nóng):
- Tổng ≈ **0,6–1 lít/ngày → bình 5 lít dùng được khoảng 5–8 ngày**

Vì bình nhỏ, hệ thống **bắt buộc** phải đo được lượng nước còn lại, cảnh báo khi cần châm thêm, và không bao giờ cho bơm chạy khô. Đây là yêu cầu cốt lõi, không phải tính năng phụ.

---

## 2. Chọn phương án bơm

| Phương án | Ưu điểm | Nhược điểm |
|---|---|---|
| **A. Mỗi chậu một bơm chìm 5V** ⭐ | Rẻ (20–30k/bơm), điều khiển riêng từng chậu, dễ làm | Lưu lượng không đều tuyệt đối, phải hiệu chỉnh ml/giây |
| B. 1 bơm + van điện từ cho từng chậu | Chỉ cần 1 bơm | Van 12V đắt, cần thêm nguồn 12V, lắp phức tạp |
| C. 1 bơm + chia nhánh + béc nhỏ giọt | Rẻ nhất, đơn giản nhất | Chậu nào cũng tưới như nhau, không điều khiển riêng được |
| D. Bơm nhu động (peristaltic) | Định lượng chính xác, tự mồi nước, không bị siphon | 150–250k/bơm, chạy chậm |

**Khuyến nghị: phương án A** với 4 bơm chìm thả chung trong bình. Muốn chính xác hơn thì nâng cấp lên D sau.

---

## 3. Danh sách linh kiện (BOM)

Giá chỉ là ước lượng trên Shopee, anh kiểm tra lại khi đặt mua.

| # | Linh kiện | SL | Giá ước tính | Ghi chú |
|---|---|---|---|---|
| 1 | ESP32 DevKit V1 (chip USB CP2102 hoặc CH340) | 1 | 90–130k | Có Wi-Fi, lập trình bằng C++ (Arduino) |
| 2 | Cảm biến độ ẩm đất **điện dung** v1.2 | 4 | 20–30k/cái | **Không mua loại điện trở (2 chân kim loại) vì bị ăn mòn sau vài tuần** |
| 3 | Bơm chìm mini 3–5V | 4 | 15–30k/cái | Mua thêm 1–2 cái dự phòng |
| 4 | Module MOSFET 4 kênh, **logic level** (ví dụ AO3400 hoặc D4184) | 1 | 40–60k | Tránh module IRF520 vì không mở hết ở mức 3,3V của ESP32. Có thể dùng relay 4 kênh 5V thay thế |
| 5 | Diode 1N4007 hoặc 1N5819 | 5 | ~10k | Gắn ngược song song với mỗi bơm để chống xung điện |
| 6 | **Loadcell 5kg + module HX711** | 1 | 40–60k | Cân bình nước → biết chính xác còn bao nhiêu ml và mỗi lần tưới ra bao nhiêu |
| 7 | Phao báo mực nước (float switch) | 1 | ~20k | Lớp bảo vệ thứ hai chống chạy khô, độc lập với loadcell |
| 8 | Ống silicon (đường kính trong khớp với đầu ra của bơm, thường 6–8mm) | 3–4m | 20–40k | Đo đầu ra của bơm trước khi mua ống |
| 9 | Que cắm tưới nhỏ giọt cho chậu | 4 | 20–30k | Cố định đầu ống trong chậu |
| 10 | Nguồn adapter 5V 3A + jack DC cái | 1 | 60–90k | 4 bơm × ~0,2–0,5A + ESP32. Chỉ bật 1 bơm mỗi lúc |
| 11 | Hộp điện chống nước IP65 + ốc siết cáp | 1 | 50–80k | Ban công có nắng và mưa |
| 12 | Breadboard, dây dupont, cầu đấu (terminal), co nhiệt | 1 bộ | ~60k | |
| 13 | *(Tùy chọn)* Cảm biến nhiệt độ/độ ẩm SHT31 hoặc DHT22 | 1 | 50–100k | Có thêm dữ liệu cho phân tích và cho LLM |

**Tổng: khoảng 550–850k VNĐ.** Hàng ship thường mất 3–7 ngày, nên **đặt hàng ngay tối đầu tiên**.

---

## 4. Kiến trúc

```
┌─────────────── BAN CÔNG ───────────────┐
│ Bình 5L trên loadcell ── 4 bơm chìm ──►│ ống ─► 4 chậu (mỗi chậu 1 cảm biến ẩm)
│        │ phao                           │
│   ┌────▼──────────── ESP32 ───────────┐ │
│   │ Firmware C++:                     │ │
│   │  • đọc cảm biến mỗi 10 phút       │ │
│   │  • RULE TẠI CHỖ + CHỐT AN TOÀN    │ │  ← vẫn tưới được khi mất Wi-Fi hoặc server sập
│   │  • gửi telemetry, nhận cấu hình   │ │
│   └───────────────┬───────────────────┘ │
└───────────────────┼─────────────────────┘
                    │ MQTT / HTTPS
          ┌─────────▼──────────┐
          │ Backend FastAPI    │── Postgres (telemetry, sự kiện tưới, cấu hình)
          │  • Watering Engine │── Open-Meteo (dự báo mưa, nắng nóng)
          │    + reason codes  │── Telegram bot (cảnh báo, hỏi đáp)
          │  • API cấu hình    │── LLM agent (Claude): hỏi đáp, gợi ý ngưỡng cho từng loại cây
          └────────────────────┘
```

**Nguyên tắc thiết kế quan trọng nhất:** *edge giữ quyền an toàn, cloud chỉ để tối ưu.*
ESP32 phải tự tưới đúng và an toàn kể cả khi không có mạng. Server chỉ gửi xuống cấu hình và gợi ý, không bao giờ trực tiếp ra lệnh bật bơm vô hạn.

### Đối chiếu với kinh nghiệm Decision Engine của anh

| Ngân hàng | Hệ thống tưới |
|---|---|
| Hồ sơ vay | Một lần đọc cảm biến của một chậu |
| Knock-out rules | Bình gần cạn, phao báo hết nước, ngoài khung giờ tưới, đã đạt lượng tưới tối đa trong ngày |
| Scorecard | "Mức độ khát" = độ ẩm, nhiệt độ, nắng và lượng tưới gần đây |
| Approve / Refer / Decline + reason code | `WATER` / `WAIT` / `SKIP` + `MOISTURE_BELOW_35`, `TANK_LOW`, `RAIN_FORECAST`... |
| Audit trail | Log mọi quyết định cùng phiên bản rule |

Khi đi phỏng vấn, đây chính là câu chuyện cầu nối giữa 12 năm kinh nghiệm cũ và dự án mới.

---

## 5. Logic tưới (bản đầu tiên)

```
Mỗi 10 phút, với từng chậu:
  độ_ẩm = trung vị của 10 lần đọc, quy đổi sang % theo hiệu chỉnh khô/ướt riêng của chậu đó
  NẾU phao báo hết nước HOẶC bình < 300ml        → SKIP: TANK_LOW (và cảnh báo)
  NẾU ngoài khung giờ 6–8h hoặc 17–19h           → WAIT: OUTSIDE_WINDOW
  NẾU vừa tưới chậu này chưa quá 45 phút         → WAIT: SOAKING (nước cần thời gian thấm, cảm biến báo trễ)
  NẾU lượng tưới hôm nay ≥ mức tối đa của chậu   → SKIP: DAILY_MAX
  NẾU dự báo mưa và chậu bị mưa hắt tới          → SKIP: RAIN_FORECAST
  NẾU độ_ẩm < ngưỡng_dưới của loại cây           → WATER: bơm một liều (ví dụ 80ml)
  NGƯỢC LẠI                                       → WAIT: MOISTURE_OK
Sau mỗi lần bơm: lấy khối lượng bình trước trừ sau để ra số ml thực tế đã tưới.
  Bơm chạy mà bình không nhẹ đi → bơm hỏng, ống tắc hoặc tuột ống → khóa kênh đó và cảnh báo.
```

### Chốt an toàn, cài cứng trong firmware (server không thể ghi đè)
1. Mỗi lần bơm chạy tối đa **30 giây**
2. Chỉ **1 bơm** chạy tại một thời điểm, tránh sụt nguồn
3. Phao báo cạn thì **tắt mọi bơm ngay**, bất kể rule nào
4. Có giới hạn tổng lượng nước mỗi ngày cho từng chậu
5. Khi khởi động, mọi chân điều khiển bơm ở mức LOW
6. Cảm biến cho giá trị vô lý (0% hoặc 100% liên tục) thì **không tưới theo cảm biến đó**, chỉ cảnh báo

---

## 6. Lưu ý kỹ thuật dễ sai

- **Siphon:** nếu bình đặt cao hơn miệng ống ở chậu, nước sẽ tự chảy tiếp sau khi bơm tắt, có thể làm cạn cả bình. Cách khắc phục: **đặt bình thấp hơn chậu**, hoặc khoét một lỗ thông khí nhỏ trên ống ở đoạn cao nhất.
- **ESP32 ADC:** cảm biến phải nối vào **ADC1** (GPIO 32–39). ADC2 không đọc được khi Wi-Fi đang bật.
- **Hiệu chỉnh cảm biến:** từng cảm biến có giá trị khô và ướt khác nhau. Đo giá trị ngoài không khí (khô) và khi nhúng trong cốc nước (ướt), rồi lưu theo từng chậu.
- **Hiệu chỉnh bơm:** đo số ml/giây của từng bơm bằng cốc đong hoặc bằng loadcell. Các bơm thường lệch nhau 20–30%.
- **Đất nối chung (GND):** GND của nguồn 5V, ESP32 và module MOSFET phải nối chung với nhau.
- **Chống nước:** cắm cảm biến sao cho phần mạch điện tử ở trên mặt đất. Phủ keo hoặc sơn chống ẩm lên mạch cảm biến, luồn dây vào hộp qua ốc siết cáp.
- **Thử trên bàn trước:** dùng thau nước và cốc đong, chạy thử 2–3 ngày rồi mới mang ra ban công.

### Sơ đồ chân gợi ý

| Chức năng | Chân ESP32 |
|---|---|
| Cảm biến ẩm chậu 1–4 | GPIO 32, 33, 34, 35 (ADC1) |
| Bơm 1–4 (cổng điều khiển MOSFET) | GPIO 25, 26, 27, 13 |
| HX711 DT / SCK | GPIO 16 / 17 |
| Phao báo nước | GPIO 18 (INPUT_PULLUP) |
| SHT31 (I2C) | SDA 21 / SCL 22 |
