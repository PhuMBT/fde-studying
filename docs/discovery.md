# Discovery: hệ thống tưới ban công

Ngày: ____ · Khách hàng: chính anh (và người cùng nhà)

## 1. Mục tiêu
- Vấn đề hiện tại khi tưới tay là gì? (quên tưới, đi vắng, tưới không đều...)
- Thế nào thì gọi là thành công? (ví dụ: đi vắng 5 ngày cây không héo, mỗi tuần chỉ châm nước 1 lần)

## 2. Từng chậu

| Chậu | Loại cây | Kích thước chậu (D × R × C, cm) | Nắng chiếu (giờ nào đến giờ nào) | Bị mưa hắt tới? | Có lỗ thoát nước, đĩa hứng? |
|---|---|---|---|---|---|
| 1 | Sử quân tử | 30 × 30 × 60 | 6:00–12:00 | Có | Có lỗ thoát, có đĩa hứng |
| 2 | Hoa hồng | 40 × 40 × 40 | 6:00–12:00 | Có | Có lỗ thoát, có đĩa hứng |
| 3 | Dành dành | 30 × 30 × 30 | 6:00–12:00 | Có | Có lỗ thoát, có đĩa hứng |
| 4 | *Trống, sẽ trồng hoa hồng* | 30 × 30 × 30 | 6:00–12:00 | Có | Có lỗ thoát, có đĩa hứng |

> Ghi nhận 2026-12-18: 3 chậu đang trồng cần khoảng 2–3,3 lít/ngày, nên bình 5 lít chỉ đủ 1,5–2 ngày. Cần chốt lại nguồn nước (xem DESIGN.md, mục 1c).

## 3. Môi trường
- Khoảng cách từ ổ điện đến chậu xa nhất: ___ m
- Sóng Wi-Fi ở ban công: mạnh, yếu hay không có
- Vị trí đặt bình 5L: cao hơn hay thấp hơn miệng chậu? (rủi ro siphon)
- Chỗ đặt hộp điện có tránh được mưa và nắng trực tiếp không?

## 4. Vận hành
- Lâu nhất anh đi vắng bao nhiêu ngày? Lúc đó ai châm nước?
- Muốn nhận cảnh báo qua kênh nào? (Telegram, Zalo...)
- Ai khác trong nhà sẽ đụng vào hệ thống?

## 5. Ràng buộc
- Ngân sách linh kiện: ___
- Thẩm mỹ: có cần giấu dây, giấu bình không?
- Hàng xóm: nước tràn có chảy xuống tầng dưới không?

## 6. Rủi ro và giả định
| Rủi ro / giả định | Khả năng xảy ra | Ảnh hưởng | Cách giảm thiểu |
|---|---|---|---|
| Bơm chạy khô | | | Loadcell + phao + chốt 30 giây |
| Nước tràn ra sàn | | | |
| Mất Wi-Fi | | | Engine chạy ngay trên ESP32 |
| | | | |

## 7. Kết luận: những gì cần sửa trong DESIGN.md và `default_balcony()`
-
