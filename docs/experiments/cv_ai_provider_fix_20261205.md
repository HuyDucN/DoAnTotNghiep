# Khắc phục lỗi model AI trong lượt hiệu chỉnh

Ngày kiểm tra: 05/12/2026. Đã chạy lại thành công 5/5 CV hiệu chỉnh trong thư mục mới.

## Nguyên nhân đã xác minh

Lượt `calibration-20261205` có 15 lần gọi lỗi HTTP 503, loại `InternalServerError`; chưa nhận được nội dung phản hồi mô hình. Endpoint `api1.shupremium.com/v1` trả mã `model_not_found` với thông báo không có kênh phục vụ `gpt-4o-mini` cho nhóm khóa `Grok-Heavy`. Danh sách model được khóa hiện tại cấp quyền có 14 ID; không có `gpt-4o-mini`.

Vì cả 5 CV lỗi xử lý, bộ chấm giữ dự đoán rỗng và F1 tên bằng 0 theo thiết kế. Đây là điểm của lượt vận hành thất bại; không dùng số 0 đó để kết luận khả năng trích xuất của mô hình.

## Cách khắc phục đã thực hiện

1. Kiểm tra model `grok-4.20-0309-non-reasoning` có trong danh sách model được cấp quyền.
2. Thử một yêu cầu JSON ngắn, không gửi CV; endpoint trả JSON hợp lệ và cùng ID model.
3. Chuẩn bị lần chạy `calibration-grok-20261205` với đúng 5 CV hiệu chỉnh, cùng hash đầu vào, nhãn, policy và prompt như lượt cũ.
4. Gọi AI với `--model grok-4.20-0309-non-reasoning`, dùng khóa và endpoint hiện có. Không đổi `.env`, dữ liệu nhãn hoặc mã nghiệp vụ của ứng dụng.
5. Giữ nguyên toàn bộ phản hồi, kết quả và nhật ký lỗi của lượt cũ; chấm lượt mới riêng.

ID model trong báo cáo là tên do nhà cung cấp API công bố và trả về, không phải kiểm chứng độc lập danh tính/hạ tầng mô hình phía sau nhà cung cấp.

## Kết quả trên 5 CV hiệu chỉnh

| Chỉ số | Bộ luật | AI với model được cấp quyền |
|---|---:|---:|
| CV xử lý thành công | 5/5 | 5/5 |
| Micro-Precision tên | 0,928571 | 1,000000 |
| Micro-Recall tên | 0,520000 | 0,960000 |
| Micro-F1 tên | 0,666667 | 0,979592 |
| Macro-F1 tên theo CV | 0,611429 | 0,986667 |
| Micro-F1 cặp tên–trạng thái | Không có đầu ra trạng thái | 0,775510 |

AI nhận diện đúng 24/25 tên, không có tên công nghệ dự thừa và bỏ sót Git ở CV-03. Về trạng thái, AI gán 4 kỹ năng thực hành trong học tập/đồ án thành `applied`, và JavaScript chỉ liệt kê thành `applied`. Đây là 5 cặp tên–trạng thái sai; tên Git bị bỏ sót tạo thêm 1 cặp thiếu. Không sửa nhãn để làm tăng điểm.

Cả 5 CV AI đều thành công ngay lần gọi đầu, tổng 5 lần gọi CV; không dùng fallback bộ luật. Kết quả chỉ có một lần lặp trên 5 CV hiệu chỉnh, chưa chứng minh độ ổn định hoặc kết quả trên 25 CV đánh giá cuối.

## Nơi xem minh chứng

- [Nhật ký chẩn đoán đã che thông tin bí mật](cv_ai_provider_diagnostic_20261205.json).
- [Báo cáo AI lượt mới](runs/calibration-grok-20261205/ai-context-scores.md) và [JSON chi tiết](runs/calibration-grok-20261205/ai-context-scores.json).
- [Báo cáo bộ luật cùng lượt](runs/calibration-grok-20261205/rule-scores.md).
- [Cấu hình model lượt mới](runs/calibration-grok-20261205/ai-context/config.json).
- [Lượt AI lỗi ban đầu](runs/calibration-20261205/ai-context-scores.md).

## Cách tránh lặp lại lỗi

Với khóa API hiện tại, truyền model rõ ràng qua `--model grok-4.20-0309-non-reasoning` theo hướng dẫn cập nhật. Các lệnh không có `--model` vẫn lấy `OPENAI_MODEL` từ cấu hình hiện hành và có thể gọi lại `gpt-4o-mini`.

Không chạy lại `--resume` trên lượt cũ để mong sửa các mẫu đã ghi lỗi: tùy chọn này giữ nguyên bản ghi đã hoàn tất. Muốn chạy lại với model/cấu hình khác, tạo thư mục mới và giữ lý do thay đổi.
