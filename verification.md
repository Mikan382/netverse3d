# Kết quả kiểm tra #243

Mã nguồn `aa891afe26ec7a45cc79b8c8b68cec165fdd06e3`, ngày 2026-12-06 (Asia/Saigon).

- `node --test packages/game-assets/tools/library-city.test.mjs packages/game-assets/tools/library-city-browser.test.mjs`: 14 qua, 0 lỗi, 0 bỏ qua.
- Game-assets trong pipeline đầy đủ: 599 ca, 598 qua, 0 lỗi, 1 bỏ qua. Ca bỏ qua là kiểm file gốc/file xuất được lưu bằng LFS trên CI; nội dung GLB thật ở local đã được kiểm riêng.
- `node packages/game-assets/tools/check.mjs --require-content`: `Game assets are valid.`
- [CI của PR #640](https://github.com/netverse3d/netverse3d/actions/runs/47630224808): thành công. PR có 8/8 check xanh: verify, repo, game-assets, web-3d, plan, trace, secrets, validate.
- Browser với GLB thật: xem `browser-evidence.json` và ảnh trong nhánh bằng chứng này.

## Local chưa xanh toàn bộ

Các lượt `pnpm verify` và `pnpm verify --concurrency=1` chưa có một lượt hoàn tất xanh toàn bộ. Không sửa mã ngoài phạm vi hoặc nới test để cho qua.

1. Lượt đầu: payment TypeScript không thấy trường refund idempotency trong Prisma Client đã sinh cũ. Sinh lại bằng `pnpm -r --if-present prisma:generate`, payment lint qua; không đổi file tracked.
2. Lượt song song tiếp theo: nest-kit có một test HTTP timeout 5 giây. Chạy riêng `pnpm --filter @netverse/nest-kit test --runInBand`: 16 suite và 109 test qua.
3. Contracts có 7 lỗi vì Node dùng đường dẫn TEMP dạng tên ngắn Windows, Git trả tên đầy đủ. Đặt `TEMP`/`TMP` riêng cho tiến trình sang thư mục dài thống nhất: 52/52 test qua.
4. Lượt đầy đủ tuần tự sau đó: test UI `notices.test.mjs` lỗi EBUSY khi đọc `DevToolsActivePort`, test tooltip nhận `delayed-open` thay `instant-open`. Chạy lại riêng gói UI qua Turbo: 8/8 browser test qua, 0 bỏ qua; không sửa mã hoặc tăng timeout.
5. Lượt đầy đủ cuối: test scripts `screenshot giữ đúng viewport dù nội dung trang dài hơn khung hình` lỗi EBUSY khi dọn thư mục tạm tại `scripts/browser/cdp.test.mjs:49`. Bộ scripts 491/492 qua; pipeline dừng trước các bước sau. Không kết luận các bước chưa chạy là đạt.

AC-7 giữ trạng thái chưa đạt ở local. Các lỗi còn lại thuộc helper/test Windows ngoài vùng library/tools mà #243 cho sửa.

## Review

Đã gửi review request cho baodhg, không tag bổ sung và không bật tự merge. [Comment bàn giao của Bảo](https://github.com/netverse3d/netverse3d/pull/640#issuecomment-7454917714) yêu cầu giữ PR trong hợp đồng viewer #243, làm công trình ở PR riêng và không coi comment là approval mỹ thuật hay cho phép tự merge.
