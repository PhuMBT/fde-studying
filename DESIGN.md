# Thiết kế: Hệ thống tưới tự động cho chậu cây ban công

**Đã chốt (2026-12-18):** 4 chậu cây lớn (chi tiết ở mục 1b). **⚠️ Cần chốt lại nguồn nước:** bình 5 lít không đủ cho 4 chậu cỡ này, xem mục 1c. **Đã biết:** cả 4 chậu có nắng 6:00–12:00, bị mưa hắt tới, có lỗ thoát nước và đĩa hứng (mục 1d). **Giả định (sửa lại nếu khác):** có ổ điện và Wi-Fi ở ban công. Linh kiện mua trên Shopee.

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

## 1b. Bốn chậu thật và cấu hình khởi điểm

Các con số dưới đây là **ước lượng khởi điểm** (lượng nước mất qua bề mặt chậu × hệ số của từng loại cây, cho ngày nắng nóng). Chúng sẽ được hiệu chỉnh bằng số liệu đo thật từ Tuần 2.

| Chậu | Cây | Kích thước (cm) | Đất | Nước/ngày (ước tính) | Ngưỡng dưới | Liều | Tối đa/ngày | Đặc điểm cần lưu ý |
|---|---|---|---|---|---|---|---|---|
| 1 | Sử quân tử | 30×30×60 | ~54 L | **0,8–1,5 L** | 35% | 500 ml | 1.500 ml | Dây leo nhiều lá nên uống nhiều nhất. Chậu sâu 60cm: cảm biến chỉ đo được lớp đất 8–10cm trên cùng |
| 2 | Hoa hồng | 40×40×40 | ~64 L | **0,8–1,2 L** | 40% | 600 ml | 1.500 ml | Thích tưới sâu, ít lần; tránh làm ướt lá (dễ bị nấm), tưới sáng sớm |
| 3 | Dành dành | 30×30×30 | ~27 L | **0,4–0,6 L** | 45% | 300 ml | 900 ml | Thích đất ẩm đều nhưng **rất sợ úng**; ưa đất hơi chua |
| 4 | *(trống, sẽ trồng hoa hồng)* | 30×30×30 | ~27 L | 0,3–0,5 L | 40% | 300 ml | 600 ml | **Tắt kênh 4 cho đến khi trồng.** 2–3 tuần đầu sau khi trồng cần tưới thường xuyên hơn |

## 1c. ⚠️ Phát hiện quan trọng: bình 5 lít không đủ

- 3 chậu đang trồng: **khoảng 2–3,3 lít/ngày**. Khi trồng thêm chậu 4: **khoảng 2,3–3,8 lít/ngày**
- → **Bình 5 lít chỉ dùng được 1,5–2 ngày.** Gần như ngày nào cũng phải châm, mất luôn ý nghĩa của tưới tự động

Đây là tình huống FDE gặp thường xuyên: **yêu cầu ban đầu của khách hàng mâu thuẫn với số liệu thực tế**. Việc của FDE là đưa ra các phương án kèm đánh đổi để khách chọn:

| Phương án | Bình cạn sau | Chi phí thêm | Ghi chú |
|---|---|---|---|
| Giữ bình 5L | 1,5–2 ngày | 0 | Hệ thống thành ra chỉ "tưới hộ khi quên", không đi vắng được |
| ⭐ **Thùng nhựa 25–30L có nắp** | **7–10 ngày** | 80–150k | Đơn giản nhất. Phải đổi loadcell 5kg sang loại 50kg |
| Nối vòi nước + van điện từ | Không giới hạn | 150–300k | Cần có vòi ở ban công. Van kẹt thì **ngập ban công**, nên bắt buộc thêm cảm biến rò rỉ và một van khóa tay |
| Phủ gốc (vỏ thông, rơm, xơ dừa) | Kéo dài thêm 20–30% | ~50k | Nên làm thêm, kết hợp được với mọi phương án |

**Khuyến nghị: thùng 25–30L kết hợp phủ gốc.** Vẫn đo lượng nước bằng cân, vẫn cảnh báo châm nước, vẫn chống chạy khô như thiết kế cũ.

## 1d. Nắng, mưa, đĩa hứng: hệ quả cho thiết kế

| Thông tin | Hệ quả |
|---|---|
| **Nắng 6:00–12:00** (khoảng 6 tiếng nắng sáng) | Hợp với cả 3 loại cây: hồng cần ít nhất 6 tiếng nắng, dành dành thích nắng sáng. Đất mất nước nhiều nhất trong buổi sáng, nên **khung tưới chính là 6:00–8:00**: tưới ngay đầu giờ nắng để cây có nước dùng cả buổi. Khung chiều 17:00–19:00 để bù khi trời nóng |
| **Bị mưa hắt tới** | Rule `RAIN_FORECAST` giờ áp dụng cho cả 4 chậu. Hộp điện phải đạt **IP65**, mạch của cảm biến phải phủ keo chống ẩm. **Thùng nước phải có nắp** để nước mưa không làm sai số đo của cân, và để không thành chỗ muỗi đẻ trứng |
| **Có lỗ thoát và đĩa hứng** | Tưới dư hoặc mưa to thì nước đọng trong đĩa. Đĩa đọng nước lâu vừa thành **ổ muỗi**, vừa làm **dành dành dễ thối rễ**. Nên lót sỏi hoặc kê chân cho đáy chậu cao hơn mặt nước trong đĩa. Liều tưới nên vừa đủ để hạn chế nước dư (bộ giả lập có đo cột `drained_ml`) |

Dù chọn phương án nào, hệ thống vẫn **bắt buộc** phải đo được lượng nước còn lại, cảnh báo khi cần châm thêm, và không bao giờ cho bơm chạy khô.

---

## 2. Chọn phương án bơm

| Phương án | Ưu điểm | Nhược điểm |
|---|---|---|
| **A. Mỗi chậu một bơm chìm 5V** ⭐ | Rẻ (20–30k/bơm), điều khiển riêng từng chậu, dễ làm | Lưu lượng không đều tuyệt đối, phải hiệu chỉnh ml/giây |
| B. 1 bơm + van điện từ cho từng chậu | Chỉ cần 1 bơm | Van 12V đắt, cần thêm nguồn 12V, lắp phức tạp |
| C. 1 bơm + chia nhánh + béc nhỏ giọt | Rẻ nhất, đơn giản nhất | Chậu nào cũng tưới như nhau, không điều khiển riêng được |
| D. Bơm nhu động (peristaltic) | Định lượng chính xác, tự mồi nước, không bị siphon | 150–250k/bơm, chạy chậm |

**Khuyến nghị: phương án A, nhưng dùng bơm 12V thay vì 5V.**

Lý do đổi sang 12V là **cột áp** (độ cao bơm đẩy nước lên được). Chậu 1 cao 60cm, và bình phải đặt **thấp hơn** miệng chậu để tránh siphon, nên bơm phải đẩy nước lên ít nhất 70–80cm, cộng thêm ma sát trong ống. Bơm mini 5V chỉ đẩy được tối đa khoảng 40–100cm, và càng gần mức tối đa thì nước càng chảy yếu. Bơm chìm 12V loại không chổi than (brushless) đẩy được 2–3m, bền hơn, và mỗi lần tưới 300–600ml chỉ mất 15–30 giây.

---

## 3. Danh sách linh kiện (BOM)

Giá chỉ là ước lượng trên Shopee, anh kiểm tra lại khi đặt mua.

| # | Linh kiện | SL | Giá ước tính | Ghi chú |
|---|---|---|---|---|
| 1 | ESP32 DevKit V1 (chip USB CP2102 hoặc CH340) | 1 | 90–130k | Có Wi-Fi, lập trình bằng C++ (Arduino) |
| 2 | Cảm biến độ ẩm đất **điện dung** v1.2 | 4 | 20–30k/cái | **Không mua loại điện trở (2 chân kim loại) vì bị ăn mòn sau vài tuần** |
| 3 | **Bơm chìm 12V không chổi than, cột áp ≥ 2m** | 4 | 80–150k/cái | **Đã đổi từ 5V** (xem mục 2). Chậu 4 chưa trồng nên mua 3 cái trước cũng được |
| 4 | Module MOSFET 4 kênh, **logic level** (ví dụ AO3400 hoặc D4184) | 1 | 40–60k | Tránh module IRF520 vì không mở hết ở mức 3,3V của ESP32. Có thể dùng relay 4 kênh 5V thay thế |
| 5 | Diode 1N4007 hoặc 1N5819 | 5 | ~10k | Gắn ngược song song với mỗi bơm để chống xung điện |
| 6 | **Loadcell + module HX711**: *chờ chốt bình*. Bình 5L dùng loại 5kg; thùng 25–30L dùng bộ 4 loadcell 50kg (half-bridge) | 1 bộ | 40–80k | Cân bình nước → biết chính xác còn bao nhiêu ml và mỗi lần tưới ra bao nhiêu |
| 7 | Phao báo mực nước (float switch) | 1 | ~20k | Lớp bảo vệ thứ hai chống chạy khô, độc lập với loadcell |
| 8 | Ống mềm (đường kính trong khớp với đầu ra của bơm) + cút chữ T | 5–6m | 30–50k | Đo đầu ra của bơm trước khi mua ống |
| 9 | Que cắm tưới nhỏ giọt | 6 | 30–40k | **Chậu 1 và chậu 2 mỗi chậu cắm 2 que** để nước thấm đều chậu lớn |
| 10 | **Nguồn adapter 12V 3A** + jack DC cái | 1 | 70–100k | **Đã đổi từ 5V.** Chỉ bật 1 bơm mỗi lúc |
| 10b | **Mạch hạ áp 12V → 5V** (LM2596 hoặc Mini-360) | 1 | 15–25k | **Mới thêm**, để cấp nguồn cho ESP32 từ adapter 12V |
| 11 | Hộp điện chống nước IP65 + ốc siết cáp | 1 | 50–80k | Ban công có nắng và mưa |
| 12 | Breadboard, dây dupont, cầu đấu (terminal), co nhiệt | 1 bộ | ~60k | |
| 13 | *(Tùy chọn)* Cảm biến nhiệt độ/độ ẩm SHT31 hoặc DHT22 | 1 | 50–100k | Có thêm dữ liệu cho phân tích và cho LLM |

**Tổng: khoảng 800k–1,1 triệu VNĐ** (tăng so với bản trước vì bơm 12V, chưa tính thùng nước lớn). Hàng ship thường mất 3–7 ngày, nên **đặt hàng ngay tối đầu tiên**.

---

## 4. Kiến trúc

```
┌─────────────── BAN CÔNG ───────────────┐
│ Thùng nước trên cân ── 4 bơm 12V ─────►│ ống ─► 4 chậu (mỗi chậu 1 cảm biến ẩm)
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
  NẾU độ_ẩm < ngưỡng_dưới của loại cây           → WATER: bơm một liều theo cấu hình của chậu (300–600ml)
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
- **Chậu sâu (chậu 1 cao 60cm):** cảm biến chỉ đo được lớp đất trên cùng. Lớp mặt khô trong khi đáy chậu còn ướt là chuyện bình thường. Cắm cảm biến cách gốc khoảng 1/3 bán kính chậu, cắm hết chiều dài que đo, và đặt **cách xa que tưới** để không đọc nhầm chỗ vừa được tưới ướt. Sau này có thể thêm cảm biến thứ hai cho chậu 1.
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
