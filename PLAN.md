# Kế hoạch 8 tuần: BA ngân hàng → Forward Deployed Engineer

**Bắt đầu:** tuần sau ngày 2026-12-18 · **Nhịp học:** 3 tiếng mỗi tối, 7 tối/tuần (~165 giờ)
**Bài toán thực hành:** hệ thống tưới tự động cho chậu cây ban công, xem thiết kế chi tiết ở [DESIGN.md](DESIGN.md)
**Mục tiêu sau 8 tuần:** hệ thống chạy thật ngoài ban công ít nhất 1 tuần, có backend trên cloud, trợ lý AI có eval, tài liệu theo kiểu case tư vấn, và sẵn sàng phỏng vấn FDE.

> Lưu ý: 2 tháng là mục tiêu tham vọng, mà làm phần cứng còn tốn thêm thời gian lắp ráp và chờ ship hàng. Kế hoạch bỏ qua những gì anh đã biết (SQL, thống kê, tư duy lập trình C++, BA) và cắt bớt phần phụ để bù lại.

---

## ⚠️ Cập nhật 2026-12-18: hạn chót Tết, chia thành 2 giai đoạn

Khách cần hệ thống chạy được **trước Tết** (khoảng đầu tháng 2/2027), tức khoảng tuần 6 của lộ trình. Yêu cầu đã chốt ở mục 1 của DESIGN.md.

| Giai đoạn | Tuần | Nội dung | Mốc |
|---|---|---|---|
| **1. MVP cho Tết** | 1–4 | Tuần 1 giữ nguyên. Tuần 2: phần cứng và firmware, chạy pin. **Tuần 3 (đổi): cảnh báo Telegram và heartbeat healthchecks.io gửi thẳng từ ESP32.** Tuần 4: lắp ra ban công, chạy thật 3 ngày khi anh vẫn ở nhà, sửa lỗi | **Cuối tuần 4: sẵn sàng cho Tết** |
| **2. Học sâu** | 5–8 | Backend FastAPI và Postgres để lưu dữ liệu (nội dung Tuần 3–4 cũ), trợ lý AI và evals (Tuần 5 cũ), deploy (Tuần 6 cũ), dùng dữ liệu thật dịp Tết làm case study, phỏng vấn | Case study có số liệu thật từ dịp Tết |

Nội dung chi tiết từng tuần bên dưới vẫn dùng được; chỉ đổi thứ tự theo bảng trên. MQTT, OTA và dự báo thời tiết là những phần cắt trước nếu bị trễ.

---

## Cấu trúc một buổi tối (3 tiếng)

| Thời gian | Việc |
|---|---|
| 30 phút | Học khái niệm mới (chỉ đủ dùng) |
| 2 tiếng | **Tự build**: gõ code trước, kẹt quá 20 phút mới hỏi AI |
| 30 phút | Ghi `LOG.md` (làm gì, kẹt ở đâu, học được gì), rồi commit Git |

---

## Vì sao bài toán này vẫn là luyện FDE

Bài toán có đủ các phần của một dự án FDE: **discovery** (nhu cầu thật, ràng buộc thật) → **thiết bị và dữ liệu thật, lộn xộn** (cảm biến nhiễu, bơm lệch nhau) → **tích hợp** (thiết bị, cloud, thời tiết, Telegram) → **engine ra quyết định** → **AI** → **deploy và vận hành thật**. Khách hàng chính là anh. Khác biệt lớn nhất: hệ thống phải chạy ngoài đời thật, không phải trên dữ liệu giả lập.

Phần firmware viết bằng C++ nên anh tận dụng được ngay kỹ năng sẵn có.

---

## Tuần 1: Discovery, đặt hàng, Python cấp tốc
- [ ] **Tối 1:** trả lời bảng câu hỏi discovery trong DESIGN.md, chốt số chậu, **đặt hàng Shopee ngay**
- [ ] Cài môi trường: Python 3.12, `uv`, VS Code, Git, GitHub, PlatformIO (cho ESP32)
- [ ] Python cho người biết C++: kiểu dữ liệu, list/dict, comprehension, class, exception, module; làm 15–20 bài trên exercism.org
- [ ] `pandas`: làm lại những thao tác SQL quen thuộc
- [ ] **Build (trong lúc chờ hàng):** *bộ giả lập* bằng Python gồm chậu cây mất ẩm theo nhiệt độ và nắng, bình nước, các bơm → sinh dữ liệu telemetry giả. Bộ giả lập này sẽ dùng để test backend suốt dự án.
- [ ] Viết phiên bản đầu tiên của Watering Engine bằng Python (logic ở mục 5 DESIGN.md), kèm test `pytest`

**Đầu ra:** bộ giả lập, engine bản đầu có test, linh kiện đang được ship.

## Tuần 2: Phần cứng và firmware C++
- [ ] ESP32: blink LED, Wi-Fi, đọc analog, Serial log
- [ ] Hiệu chỉnh 4 cảm biến ẩm (giá trị khô và ướt), hiệu chỉnh loadcell (cân 1 vật đã biết khối lượng), đo ml/giây của từng bơm
- [ ] Nối bơm qua module MOSFET, gắn diode chống xung, nối GND chung
- [ ] Chuyển Watering Engine sang **C++ trên ESP32** để chạy được khi offline, cài đủ 6 chốt an toàn
- [ ] Chạy thử trên bàn với thau nước và cốc đong trong 2–3 ngày, ghi log ra Serial

**Đầu ra:** hệ thống tự tưới được khi không có mạng. *Nếu hàng về muộn, đổi thứ tự tuần 2 và tuần 3.*

## Tuần 3: Backend API
- [ ] FastAPI, Pydantic, Postgres chạy bằng `docker compose`
- [ ] Bảng dữ liệu: `devices`, `pots` (loại cây, ngưỡng, hiệu chỉnh), `readings`, `watering_events` (có reason code và phiên bản rule)
- [ ] API: `POST /telemetry`, `GET/PUT /pots/{id}/config`, `GET /events`
- [ ] Xác thực thiết bị bằng token riêng cho từng thiết bị
- [ ] ESP32 gửi dữ liệu lên và kéo cấu hình về; thử cả với bộ giả lập
- [ ] SQL phân tích (thế mạnh của anh): chậu nào tốn nước nhất, độ ẩm theo giờ, ước tính bình cạn sau mấy ngày

**Đầu ra:** dữ liệu thật đổ về Postgres.

## Tuần 4: Tích hợp
- [ ] MQTT (Mosquitto trong docker): thiết bị publish telemetry, server publish cấu hình
- [ ] Open-Meteo API (miễn phí, không cần key): bỏ qua lần tưới nếu sắp mưa, tăng lượng nước khi nắng nóng; xử lý timeout và retry
- [ ] Telegram bot cảnh báo: bình còn dưới 20%, phao báo cạn, bơm chạy mà bình không nhẹ đi, cảm biến cho giá trị vô lý, thiết bị mất kết nối quá 30 phút
- [ ] Dự báo "bình cạn sau X ngày" dựa trên lượng nước tiêu thụ thực tế
- [ ] Vẽ sequence diagram cho từng luồng (việc anh quen làm)

**Đầu ra:** điện thoại nhận được cảnh báo thật.

## Tuần 5: AI, trợ lý chăm cây và evals
- [ ] Claude API: structured output, tool use
- [ ] **Agent qua Telegram** với các tool `query_readings` (SQL chỉ đọc), `get_pot_config`, `get_weather`, `propose_config_change` (**anh phải bấm xác nhận** thì mới áp dụng)
  - "Hôm qua chậu húng quế uống bao nhiêu nước?" · "Vì sao sáng nay chậu 3 không được tưới?" (trả lời từ reason code, không bịa) · "Anh đi vắng 6 ngày thì bình có đủ không?"
- [ ] Gửi ảnh cây → LLM nhận diện loại cây → gợi ý ngưỡng độ ẩm và liều tưới (structured output), anh xác nhận rồi mới lưu
- [ ] **Evals:** 30 câu hỏi có đáp án chuẩn tính bằng SQL, đo tỉ lệ trả lời đúng; một bảng tham chiếu ngưỡng cho 10 loại cây để chấm phần gợi ý ngưỡng; chạy lại eval mỗi lần đổi prompt

**Đầu ra:** trợ lý trả lời đúng dựa trên dữ liệu thật, kèm con số độ chính xác đo được.

## Tuần 6: Deploy và lắp đặt thật
- [ ] Đưa backend, Postgres và MQTT lên cloud (Render, Fly.io hoặc một VPS nhỏ); quản lý secret đúng cách
- [ ] Cập nhật firmware từ xa (OTA) cho ESP32
- [ ] GitHub Actions chạy test và eval mỗi lần push
- [ ] Giám sát: heartbeat của thiết bị, log có cấu trúc, chi phí token LLM
- [ ] **Lắp ra ban công:** hộp chống nước, đặt bình thấp hơn chậu (tránh siphon), đi dây gọn
- [ ] Viết runbook ngắn: xử lý khi mất Wi-Fi, khi bơm hỏng, khi cần châm nước

**Đầu ra:** hệ thống chạy 24/7 ngoài ban công.

## Tuần 7: Vận hành thật và đóng gói case study
- [ ] Để hệ thống chạy cả tuần; mỗi tối 1 tiếng sửa lỗi phát sinh từ thực tế (chắc chắn sẽ có)
- [ ] Đo kết quả: % thời gian độ ẩm nằm trong vùng mục tiêu, số ml đã tưới, số lần phải can thiệp tay
- [ ] README dạng case: Bối cảnh → Discovery → Giải pháp → Kiến trúc → Kết quả → Sự cố thực tế và cách xử lý → Bài học
- [ ] Video demo 3–5 phút (quay cảnh bơm chạy, cảnh báo trên Telegram, hỏi đáp với agent)
- [ ] **Mock customer case 30 phút mỗi ngày, đề bài vẫn về ngân hàng** (ví dụ "Ngân hàng muốn giảm thời gian duyệt vay SME từ 5 ngày xuống 1 ngày bằng AI") để giữ lợi thế nghiệp vụ khi đi phỏng vấn

## Tuần 8: Phỏng vấn và ứng tuyển
- [ ] Coding: mỗi tối 1,5 tiếng LeetCode easy–medium bằng Python
- [ ] System design: hệ IoT kết hợp AI (cân nhắc edge hay cloud, chế độ offline, độ tin cậy) và ứng dụng LLM (RAG, agent, eval)
- [ ] 6–8 câu chuyện STAR từ 12 năm làm BA ngân hàng
- [ ] Sửa CV, đưa dự án lên đầu; ứng tuyển FDE, Solutions Engineer, AI Engineer

---

## Định vị

> **"12 năm làm Decision Engine và LOS trong ngân hàng; tự thiết kế, build và vận hành một hệ thống IoT kết hợp AI chạy thật, từ phần cứng đến cloud."**

Câu chuyện cầu nối cho buổi phỏng vấn: Watering Engine được thiết kế giống hệt Decision Engine (knock-out rules, chấm điểm, reason codes, audit trail). Bảng đối chiếu nằm trong DESIGN.md.

## Nguyên tắc

1. **Mỗi tuần phải có một thứ chạy được.**
2. **Tự gõ code trước**, AI chỉ là người review.
3. **Có đo lường mới gọi là xong:** test cho code, eval cho LLM, số liệu thật cho hệ thống.
4. **An toàn nằm ở thiết bị:** ESP32 luôn có chốt cứng, cloud chỉ để tối ưu.
5. Bị trễ thì **cắt phạm vi chứ không cắt chất lượng**. Thứ tự cắt: tính năng nhận diện cây qua ảnh → MQTT (dùng HTTP thay) → OTA.
