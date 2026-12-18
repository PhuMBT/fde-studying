# Thiết kế: Hệ thống tưới tự động cho chậu cây ban công

**Phiên bản 2026-12-18 (đã chốt yêu cầu).** Lịch sử các lần đổi yêu cầu nằm ở mục 9 cuối tài liệu.

## 1. Yêu cầu đã chốt

| Hạng mục | Đã chốt | Hệ quả cho thiết kế |
|---|---|---|
| Khi nào dùng | **Chỉ khi vắng nhà** dịp lễ, Tết; ở nhà thì tưới tay | Không cần chạy quanh năm. Bật "chế độ đi vắng" trước khi đi |
| Thời gian tự chạy | **3 ngày, không ai châm nước** | Lượng nước, pin và độ phức tạp đều giảm nhiều |
| Nguồn nước | **4 bình 5 lít, mỗi chậu một bình** | Chậu này hỏng không ảnh hưởng chậu khác. Không cần thùng lớn |
| Điện | **Ban công không có ổ điện** | Chạy ắc quy 12V, ESP32 ngủ sâu giữa các lần đo |
| Cảnh báo | **Telegram** | ESP32 gửi thẳng lên Telegram, không bắt buộc phải có server riêng |
| Ngân sách linh kiện | **Dưới 1 triệu VNĐ** | Bỏ loadcell, dùng bơm màng 12V giá rẻ (mục 4) |
| Nắng, mưa, thoát nước | Nắng 6:00–12:00, bị mưa hắt, có lỗ thoát và đĩa hứng | Hộp điện IP65, bình phải có nắp, tưới sáng sớm |
| Rủi ro nước tràn | Không chảy xuống tầng dưới. Nếu lỗ thoát ban công bị tắc thì 20L chỉ ngập sàn khoảng 2cm | **Rủi ro được giới hạn sẵn:** nguồn nước chỉ có 20L, nên kể cả bơm bị kẹt chạy mãi thì thiệt hại tối đa cũng chỉ là ướt sàn. Đây là một lý do nữa để **không** nối thẳng vào vòi nước. Kiểm tra lỗ thoát nước ban công trước khi đi |
| Hạn chót | **Trước Tết** (khoảng đầu tháng 2/2027) | Lắp xong và chạy thử ít nhất 1 tuần trước khi đi |
| Wi-Fi ở ban công | **Có, sóng tốt** | Gửi Telegram trực tiếp từ ESP32, không cần bộ kích sóng |

## 2. Bốn chậu và cấu hình khởi điểm

Các con số là ước lượng khởi điểm cho ngày nắng nóng. Từ Tuần 2 sẽ hiệu chỉnh bằng số đo thật.

| Chậu | Cây | Kích thước (cm) | Đất | Nước/ngày | **Nước cho 3 ngày** | Ngưỡng dưới | Liều | Tối đa/ngày |
|---|---|---|---|---|---|---|---|---|
| 1 | Sử quân tử | 30×30×60 | ~54 L | 0,8–1,5 L | **2,4–4,5 L** | 35% | 500 ml | 1.500 ml |
| 2 | Hoa hồng | 40×40×40 | ~64 L | 0,8–1,2 L | **2,4–3,6 L** | 40% | 600 ml | 1.500 ml |
| 3 | Dành dành | 30×30×30 | ~27 L | 0,4–0,6 L | **1,2–1,8 L** | 45% | 300 ml | 900 ml |
| 4 | *(trống, sẽ trồng hồng)* | 30×30×30 | ~27 L | 0,3–0,5 L | 0,9–1,5 L | 40% | 300 ml | 600 ml |

**Bình 5L có đủ không?** Đủ, nếu **tưới đẫm trước khi đi**. Lượng nước sẵn có trong đất (chậu 54–64L đất giữ được 10–11L nước) gánh phần lớn nhu cầu, bơm chỉ cần bù thêm. Giả lập 3 ngày cho thấy mỗi chậu chỉ dùng **0,6–1,4 L**, bình còn dư **3,6–4,4 L** (mục 7). Chậu sử quân tử là chậu sát nhất trong trường hợp xấu nhất. Nếu lo, có thể phủ gốc hoặc nối thông đáy bình 4 với bình 1 cho đến khi trồng chậu 4.

Lưu ý riêng từng cây: hồng nên tránh làm ướt lá và tưới sáng sớm; dành dành **sợ úng**; chậu sử quân tử sâu 60cm nên cảm biến chỉ đo được lớp đất trên cùng.

## 3. Kiến trúc

```
┌──────────────────────────── BAN CÔNG ────────────────────────────┐
│  Bình 5L ×3 (có nắp, đặt THẤP hơn chậu)                          │
│   │ ống hút + phao báo cạn                                       │
│   ▼                                                              │
│  Bơm màng 12V ×3 ──► ống ──► que tưới ──► chậu 1, 2, 3            │
│   ▲ MOSFET                         cảm biến ẩm ◄── mỗi chậu        │
│  ┌┴───────────── ESP32 (hộp IP65) ─────────────┐                  │
│  │ Ngủ sâu, 10 phút thức dậy một lần:          │                  │
│  │  1. bật nguồn cảm biến → đọc → tắt           │                  │
│  │  2. Watering Engine + chốt an toàn → bơm      │  ← chạy offline  │
│  │  3. đến hẹn thì bật Wi-Fi: gửi cảnh báo,      │                  │
│  │     báo cáo ngày, ping heartbeat             │                  │
│  └──────────────────────────────────────────────┘                 │
│  Ắc quy 12V 5Ah ──► mạch hạ áp 5V ──► ESP32                      │
└──────────────────────────────┬───────────────────────────────────┘
                               │ Wi-Fi (HTTPS)
             ┌─────────────────┼──────────────────────┐
             ▼                 ▼                      ▼
     Telegram Bot API   healthchecks.io        (Giai đoạn 2, sau Tết)
     cảnh báo, báo cáo  báo qua Telegram       Backend FastAPI + Postgres,
                        nếu ESP32 im lặng      trợ lý AI, phân tích dữ liệu
```

**Nguyên tắc:** *thiết bị tự lo an toàn và tự tưới, mạng chỉ dùng để báo tin.* Mất Wi-Fi thì cây vẫn được tưới, chỉ mất cảnh báo.

**Bản MVP trước Tết không cần server riêng.** Phần backend, dữ liệu và AI trong lộ trình học chuyển sang giai đoạn 2 (xem mục "Cập nhật 2026-12-18" ở đầu PLAN.md).

## 4. Danh sách linh kiện: dưới 1 triệu

Giá chỉ là ước lượng trên Shopee, anh kiểm tra lại khi đặt mua. Bình 5L dùng lại bình có sẵn.

| # | Linh kiện | SL | Giá ước tính | Ghi chú |
|---|---|---|---|---|
| 1 | ESP32 DevKit V1 | 1 | ~100k | |
| 2 | Cảm biến độ ẩm đất **điện dung** v1.2 | 3 | ~75k | Không mua loại điện trở (bị ăn mòn) |
| 3 | **Bơm màng 12V R385** | 3 | ~165k | Tự mồi nước, đặt ngoài bình, đẩy cao được khoảng 2m. Khi tắt thì chặn dòng, hạn chế siphon |
| 4 | Module MOSFET 4 kênh logic level (AO3400 hoặc D4184) | 1 | ~50k | Không dùng IRF520 |
| 5 | Diode 1N5819 | 4 | ~10k | Chống xung điện từ bơm |
| 6 | Phao báo mực nước (loại treo thẳng đứng) | 3 | ~60k | Treo qua lỗ khoan trên nắp bình |
| 7 | **Ắc quy axit-chì kín 12V 5Ah** | 1 | ~150k | Đủ cho khoảng 8 ngày, gấp gần 3 lần mức cần (mục 5) |
| 8 | Sạc ắc quy 12V, loại tự ngắt khi đầy | 1 | ~90k | Bỏ được nếu nhà đã có |
| 9 | Mạch hạ áp 12V → 5V (Mini-360 hoặc LM2596) | 1 | ~20k | |
| 10 | Ống mềm 5–6m + cút chữ T | 1 bộ | ~40k | Đo đầu bơm trước khi mua ống |
| 11 | Que tưới nhỏ giọt | 5 | ~30k | Chậu 1 và chậu 2 mỗi chậu 2 que |
| 12 | Hộp điện IP65 + ốc siết cáp | 1 | ~60k | |
| 13 | Điện trở chia áp đo pin (100k + 33k), dây, cầu đấu, co nhiệt, breadboard | 1 bộ | ~60k | |
| | **Tổng** | | **~910k** | |

**Khi trồng chậu 4:** mua thêm 1 bơm, 1 phao, 1 cảm biến (~100k). Module MOSFET đã sẵn kênh thứ 4.

**Đã bỏ so với bản trước:** loadcell (thay bằng phao cho từng bình và ước lượng lượng nước theo số giây bơm), bơm chìm brushless (quá đắt), adapter (không có ổ điện), thùng 30L (không cần cho 3 ngày).

## 5. Điện năng

| Thành phần | Mỗi ngày (ở 12V) |
|---|---|
| ESP32 ngủ sâu + mạch hạ áp (bo DevKit tốn 5–10mA) | ~0,15–0,25 Ah |
| Cảm biến: **chỉ cấp điện lúc đo** (mỗi cái ~5mA; để bật suốt ngày sẽ tốn thêm ~0,2 Ah/ngày) | ~0 |
| Thức dậy và bật Wi-Fi vài chục lần/ngày | ~0,01 Ah |
| Bơm R385: khoảng 6 lần/ngày × 25 giây × 0,6A | ~0,03 Ah |
| **Tổng** | **~0,2–0,3 Ah/ngày → 3 ngày ≈ 1 Ah** |

Ắc quy 5Ah chỉ nên xả khoảng 50%, tức ~2,5Ah dùng được, **gấp khoảng 2,5 lần mức cần**. Sạc đầy ở trong nhà trước mỗi chuyến đi. Ắc quy axit-chì an toàn hơn pin lithium khi để ngoài ban công nắng nóng.

## 6. Logic tưới và cảnh báo

### Watering Engine (chạy trên ESP32 mỗi 10 phút)
Thứ tự knock-out như trong `src/watering/engine.py`: `TANK_LOW` → `SENSOR_FAULT` → `OUTSIDE_WINDOW` → `SOAKING` → `DAILY_MAX` → `RAIN_FORECAST` → `MOISTURE_LOW` (tưới) → `MOISTURE_OK`.
Mỗi chậu xét theo **bình riêng** của nó. Rule `RAIN_FORECAST` của spec v0.1.0 đang chặn tưới quá tay; sửa rule này là bài change request Tuần 1.

### Chốt an toàn cài cứng trong firmware
1. Mỗi lần bơm tối đa **30 giây**
2. Chỉ **1 bơm** chạy tại một thời điểm
3. Phao của bình nào báo cạn thì **khóa bơm của bình đó**
4. Có giới hạn lượng nước mỗi ngày cho từng chậu
5. Cổng MOSFET có **điện trở kéo xuống 10k**, để bơm không tự chạy lúc ESP32 khởi động hoặc đang ngủ
6. Cảm biến cho giá trị vô lý thì không tưới theo cảm biến đó, chỉ cảnh báo
7. **Ắc quy dưới 11,5V thì dừng tưới**, chỉ gửi cảnh báo, để ắc quy không bị xả cạn

### Cảnh báo Telegram
| Mã | Khi nào | Mức |
|---|---|---|
| `DAILY_REPORT` | 20:00 mỗi ngày: độ ẩm từng chậu, nước ước tính còn lại trong từng bình, điện áp ắc quy | Thông tin |
| `TANK_LOW` | Phao của một bình báo cạn | 🔴 Khẩn |
| `NO_EFFECT` | Đã bơm nhưng 60 phút sau độ ẩm không tăng → bơm hỏng, ống tuột hoặc tắc | 🔴 Khẩn |
| `SENSOR_FAULT` | Cảm biến cho giá trị vô lý | 🟠 Cảnh báo |
| `BATTERY_LOW` | Ắc quy dưới 11,8V | 🟠 Cảnh báo |
| *(im lặng)* | ESP32 chết hoặc mất Wi-Fi nên không gửi được gì | healthchecks.io gửi Telegram khi quá 60 phút không nhận được ping |

Mỗi loại cảnh báo gửi **tối đa 1 lần mỗi 6 giờ** để không bị spam. Bot token Telegram để trong `secrets.h`, file này đã nằm trong `.gitignore`.

**Vì sao cần healthchecks.io:** thiết bị đã chết thì không thể tự báo là mình chết. Cần một bên thứ ba ngồi chờ tín hiệu ("dead man's switch"). healthchecks.io miễn phí, có sẵn tích hợp Telegram, không cần tự dựng server.

## 7. Kết quả giả lập: 3 ngày, mỗi chậu một bình 5L

Kịch bản mặc định của `uv run python -m watering.simulator`: bắt đầu với đất đủ ẩm (tưới đẫm trước khi đi), nắng nóng, có mưa hắt, không ai châm nước. Thử với 4 seed thời tiết khác nhau, dùng engine đã sửa rule mưa:

| | Sử quân tử | Hoa hồng | Dành dành |
|---|---|---|---|
| % thời gian đất khô hơn ngưỡng | 2–10% | 3–8% | 0–9% |
| Nước đã dùng | ~0,9 L | 0,7–1,4 L | 0,6–0,9 L |
| Nước còn trong bình | ~4,1 L | 3,6–4,3 L | 4,1–4,4 L |

→ Bình 5L dư sức cho 3 ngày. Số liệu thật sẽ khác, nhưng mức dư lớn như vậy cho thấy thiết kế an toàn.

## 8. Lưu ý lắp đặt và kỹ thuật

- **Wi-Fi:** sóng ở ban công tốt. Khi lắp, đặt hộp điện sao cho ăng-ten của ESP32 không bị kẹp sát ắc quy hoặc lan can kim loại, vì như vậy sóng sẽ yếu đi. Nhớ ghi lại cường độ sóng (RSSI) vào báo cáo hằng ngày.
- **Siphon:** đặt bình **thấp hơn** miệng chậu. Bơm màng khi tắt đã chặn dòng, nhưng vẫn nên đặt thấp cho chắc.
- **Bình có nắp:** để mưa không làm đầy bình, không thành ổ muỗi, và để treo phao.
- **ESP32 ADC:** cảm biến và chân đo ắc quy phải dùng **ADC1** (GPIO 32–39), vì ADC2 không đọc được khi Wi-Fi bật.
- **Hiệu chỉnh:** đo giá trị khô và ướt của từng cảm biến; đo số ml/giây của từng bơm bằng cốc đong. Firmware dùng số ml/giây này để ước lượng nước còn lại trong bình.
- **Chậu sâu (chậu 1):** cắm cảm biến cách gốc khoảng 1/3 bán kính, cắm hết que đo, đặt cách xa que tưới.
- **Đĩa hứng:** lót sỏi hoặc kê chân cho đáy chậu cao hơn mặt nước, nhất là chậu dành dành.
- **Thử trước khi đi:** chạy thử trên bàn 2–3 ngày, sau đó **chạy thật ngoài ban công 3 ngày khi anh vẫn ở nhà** rồi mới tin dùng lúc đi Tết.

### Sơ đồ chân gợi ý
| Chức năng | Chân ESP32 |
|---|---|
| Cảm biến ẩm chậu 1–4 | GPIO 32, 33, 34, 35 (ADC1) |
| Cấp nguồn cho cảm biến (chỉ bật lúc đo) | GPIO 19 |
| Đo điện áp ắc quy (qua cầu chia 100k/33k) | GPIO 36 (ADC1) |
| Bơm 1–4 (cổng MOSFET) | GPIO 25, 26, 27, 13 |
| Phao bình 1–4 (INPUT_PULLUP) | GPIO 16, 17, 18, 23 |

### Đối chiếu với Decision Engine (câu chuyện cho buổi phỏng vấn)
| Ngân hàng | Hệ thống tưới |
|---|---|
| Hồ sơ vay | Một lần đọc cảm biến của một chậu |
| Knock-out rules | Bình cạn, cảm biến hỏng, ngoài khung giờ, đang chờ thấm, quá giới hạn ngày |
| Approve / Refer / Decline + reason code | `WATER` / `WAIT` / `SKIP` + reason code |
| Audit trail | Log mọi quyết định cùng phiên bản rule |
| Champion / challenger | So sánh tưới hẹn giờ với engine bằng bộ giả lập |

## 9. Lịch sử thay đổi yêu cầu (dùng cho case study)

| Lần | Yêu cầu từ khách | Phát hiện / quyết định |
|---|---|---|
| 1 | Tưới 4 chậu, nguồn là 1 bình 5L | Với chậu nhỏ thì 5L đủ dùng khoảng 1 tuần |
| 2 | Chậu thật rất lớn (27–64L đất) | Cần 2–3,3 L/ngày → 1 bình 5L chỉ đủ 1,5–2 ngày. Chuyển sang bơm 12V vì chậu cao 60cm |
| 3 | Nắng 6:00–12:00, có mưa hắt, có đĩa hứng | Giả lập lộ ra rule "dự báo mưa" chặn tưới cả ngày → cây khô ~64% thời gian. Thành change request |
| 4 | Chỉ cần khi vắng nhà; ban công không có điện | Đưa ra 3 phương án: không dùng điện, chạy pin, kéo dây. Chọn chạy pin vì có yêu cầu cảnh báo |
| 5 | Chỉ cần 3 ngày, cảnh báo qua Telegram, ngân sách dưới 1 triệu | Bỏ loadcell, thùng lớn và adapter. Bỏ server riêng ở bản MVP |
| 6 | Dùng 4 bình 5L | Mỗi chậu một bình riêng, mỗi bình một phao. Giả lập: dư sức cho 3 ngày |
| 7 | Ban công có sóng Wi-Fi tốt | Yêu cầu đã chốt đủ. Không cần bộ kích sóng |
| 8 | Nước tràn không xuống tầng dưới; lỗ thoát tắc thì 20L chỉ ngập sàn ~2cm | Rủi ro tràn được giới hạn sẵn nhờ nguồn nước có hạn. Thêm việc kiểm tra lỗ thoát nước vào danh sách trước khi đi |
