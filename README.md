# Kiểm tra bot vỉa hè — #184 / PR #406

Ngày 03/12/2026. Mã được kiểm tra: d2acf9d của nhánh feat/184-sidewalk-bots, gộp staging 9a6d22e.

Playwright chạy Chrome với WebGL trên trang thư viện thật. Bốn trường hợp được mô phỏng 600 giây ở 30 bước/giây: không có người chơi, người chơi đứng giữa vỉa hè, đứng tại lề đầu vạch và đứng ở lề đối diện. Đây là thời gian mô phỏng, không phải 40 phút chờ theo đồng hồ thực.

- Khoảng cách bot nhỏ nhất: 0,520078 m; với người chơi: 0,857634 m.
- Không có lượt bắt đầu qua vạch khi đèn không cho phép. Đã kiểm tra tiếp tục qua hết vạch sau khi pha chuyển.
- Mỗi bot đi trên 379 m trong từng trường hợp; thời gian đứng liên tục lớn nhất 9,867 giây, gồm chờ đèn.
- Giao diện đặt nhân vật lên vỉa hè, từ chối vị trí trên đường, bật/tắt bóng của bot và dựng lại ba công thức màu đều đạt. Không có lỗi JavaScript.
- Bộ kiểm thử game-assets: 544 đạt, 1 ca chỉ chạy trên CI bỏ qua. assets:check --require-content đạt.
- pnpm verify trên Windows: lint và format đạt, test:scripts đạt 438/440; hai ca agent-hook.test.mjs tại dòng 40 và 62 lỗi Unexpected end of JSON input. Các cổng repo còn lại đã chạy riêng và đạt. Kết quả CI Linux trên PR quyết định việc merge.

![Bot đã ở trên vạch tiếp tục đi sau khi đèn đổi](crossing-red.png)

Ảnh ở giây mô phỏng 156: đèn xe nhánh west đã xanh, tín hiệu người đi bộ west là stop; hai bot đã vào vạch trước đó tiếp tục đi hết vạch.

![Đặt nhân vật để thử tránh và quay lại](player-avoidance.png)

Chi tiết số đo: [browser-acceptance.json](browser-acceptance.json).

REQ-039, ADR-0014, ADR-0019. Phần tích hợp cảnh game thuộc #256 theo chốt phạm vi của Bảo trong #184.
