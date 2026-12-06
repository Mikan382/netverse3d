# Đề xuất issue riêng: kiểm tra trình duyệt ổn định trên Windows

Nguồn: blocker AC-7 của #243, review PR #640, ADR-0036 và ADR-0046. Đây là đề xuất để người sở hữu chốt hợp đồng, không tự mở rộng PR #640.

## Vấn đề cần xác định

Helper Chrome đọc DevToolsActivePort và dọn thư mục tạm có thể gặp EBUSY trên Windows. Tooltip test cũng có lúc không mở hoặc trả delayed-open thay instant-open. Ba lượt đối chiếu base/head và bundle đã lưu trong README, chưa đủ kết luận nguyên nhân gốc của khác biệt base/head.

## Phạm vi đề xuất

- `scripts/browser/cdp.mjs`, `scripts/browser/cdp.test.mjs`: kiểm vòng đời file/profile và tiến trình Chrome, nếu tái hiện được nguyên nhân tại đây.
- `packages/ui/test/browser/tooltip.test.mjs` và helper input liên quan: kiểm chuỗi pointer và điều kiện quan sát; chỉ sửa sau khi phân biệt lỗi test với lỗi component.
- Nếu phát hiện lỗi component, cần người sở hữu bổ sung phạm vi trước khi sửa `packages/ui/src`.
- Không đổi City Catalog, assets, map, schema hoặc ngân sách.

## Tiêu chí cần chốt

- Có tái hiện kiểm soát được file lock và xác nhận helper chờ/thử lại trong thời hạn hiện có, hoặc trả lỗi rõ khi thật sự hết hạn. Không nuốt lỗi khác.
- Chrome và tài nguyên tạm của lượt chạy được dọn an toàn, không phá consumer hoặc profile khác.
- Tooltip cùng nhóm vẫn phải đạt đúng instant-open; giữ nguyên hành vi và kỳ vọng sản phẩm. Đo/ghi chuỗi input để phân biệt lỗi thời điểm với lỗi component.
- Ca screenshot vẫn trả đúng kích thước viewport.
- Chạy base/head trong cùng môi trường và pipeline verify đầy đủ, ghi chính xác lỗi/bỏ qua/phần chưa chạy.
- Không tăng timeout, bỏ test, nới kỳ vọng hoặc sửa hợp đồng để hợp thức hóa kết quả.

Chưa thực hiện thay đổi nào trong các vùng trên trong PR #640.
