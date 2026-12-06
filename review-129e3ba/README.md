# Xử lý review PR #640

Ngày kiểm: 2026-12-06 (Asia/Saigon).

## Camera khi resize

Commit sửa: `129e3ba34318bcc8abfa5a41511dea36a27973fb`.

Callback ResizeObserver chỉ cập nhật renderer/aspect, giữ vị trí camera và target. Việc căn toàn khu vẫn xảy ra khi mở/đổi map, đổi chế độ hoặc bấm nút reset. Không đổi map, model, builder, helper Chrome hoặc gói UI.

Test browser dùng thao tác xoay, pan và wheel zoom, chờ damping ổn định, resize viewport, kiểm vị trí/target được giữ và aspect bằng tỷ lệ khung; nút reset vẫn về tâm khu.

- `resize-before.log`: giữ callback cũ, thêm test/metrics để quan sát — lỗi `Resize must preserve the inspected camera position`.
- `resize-after.log`: bỏ lệnh reset khỏi resize — 14/14 test City Catalog qua, 0 bỏ qua.
- `resize-before.png`, `resize-after.png`, `reset.png`: thao tác tương tự trên GLB thật, Chrome headless/SwiftShader, viewport 1440×1100 rồi 1050×900.
- `resize-evidence.json`: camera và target lệch khoảng 0,0000098 m do damping còn lại; aspect đổi từ 1,86733 sang 1,49290, đúng tỷ lệ khung; không có lỗi JavaScript. Đây là số quan sát, không đặt ngưỡng sản phẩm hoặc ngân sách mới.

## Đối chiếu base/head cho lỗi Windows

- Base: `4b6d0ff28feca404a3df143515cc1eeb1786a2d6`.
- Head được reviewer kiểm: `aa891afe26ec7a45cc79b8c8b68cec165fdd06e3`.
- Windows 11 Pro, version 10.0.26200, build 26200; Node v22.14.0; Chrome 158.0.8127.108; SwiftShader theo helper hiện có.
- Hai worktree sạch, dùng chung bộ dependencies đã cài bằng junction; không dùng GLB cho các test UI này. TEMP/TMP là cùng một thư mục dài ngoài repo, không dùng tên rút gọn 8.3. Mỗi test tạo profile Chrome mới. Các lượt chạy tuần tự, đổi thứ tự ref theo vòng, không chạy song song với test trình duyệt khác.
- Ba cặp thử được ấn định trước; không chạy đến khi xanh. Thứ tự: base/head, head/base, base/head. Mỗi lượt có 6 ca, không bỏ qua.

Lệnh tại từng worktree:

```sh
node --test --test-concurrency=1 scripts/browser/cdp.test.mjs packages/ui/test/browser/notices.test.mjs packages/ui/test/browser/tooltip.test.mjs
```

| Vòng | Base | Head | Lỗi ở head |
| --- | --- | --- | --- |
| 1 | 6/6 qua | 5/6 qua | Tooltip test chưa vào assertion: EBUSY khi helper đọc DevToolsActivePort. |
| 2 | 6/6 qua | 5/6 qua | Tooltip Túi đồ không mở trong thời hạn hiện có. |
| 3 | 6/6 qua | 5/6 qua | Tooltip trả delayed-open thay instant-open. |

`comparison.json` và sáu file `compare-*.log` giữ kết quả từng lượt. Log chỉ thay phần đường dẫn máy bằng placeholder; không thay lỗi/kỳ vọng/kết quả. Bản gốc còn tại máy thực hiện.

**Dữ kiện:** diff base/head không thay `scripts/browser` hoặc `packages/ui`. SHA-256 của helper/test giống nhau. Build UI riêng từ từng worktree tạo 17 file có SHA-256 giống nhau từng byte, gồm HTML, JS, CSS, ảnh và font; xem `bundle-comparison.json`. Test UI này không mở City Catalog.

**Giới hạn kết luận:** đã tái hiện đúng hai loại lỗi reviewer nhắc ở head, chưa tái hiện chúng ở base trong ba lượt này. Bundle giống nhau là bằng chứng không có thay đổi mã UI trong PR, không chứng minh nguyên nhân gốc của sự khác biệt khi thực thi. Chưa phân định dứt điểm môi trường, thời điểm input hoặc ảnh hưởng khác của ngữ cảnh chạy. Không kết luận AC-7 đạt chỉ vì CI hoặc một lượt chạy lại xanh.

## Phạm vi còn lại

Chủ dự án chọn xử lý Windows riêng. Xem `windows-followup-proposal.md`; đây là đề xuất phạm vi, chưa sửa helper/test ngoài #243 và chưa mở issue mới thay người sở hữu.

[CI trên commit 129e3ba](https://github.com/netverse3d/netverse3d/actions/runs/47633164348) thành công; PR có 8/8 nhóm check xanh. Đây là kết quả độc lập với local.

Lượt `pnpm verify` đầu sau sửa ghi nhận test thời gian trong `runtime/traffic.test.mjs` mất 259,32 ms và không có kết quả kết thúc đầy đủ khi phiên lệnh bị gián đoạn.

**Lượt đầy đủ cuối đã qua:** `pnpm verify --concurrency=1`, exit 0, 26/26 tác vụ thành công, 12 dùng cache; giữ nguyên mọi test/timeout, Node v22.14.0 và TEMP/TMP dài. Thời gian Turbo 9 phút 49 giây. Không sửa helper/test ngoài phạm vi để cho qua.

Phần bỏ qua: 66 integration test payment cần cấu hình DB test, 4 smoke web-3D cần bản development/room giả, 1 ca game-assets chỉ kiểm theo dõi LFS trên CI. Tổng 71 ca bỏ qua theo điều kiện hiện có. Không kết luận các phần này đã được chạy/đạt. Xem `verify-summary.log`.

AC-7 đạt cho lượt đầy đủ cuối với điều kiện chạy nêu trên; các lỗi và giới hạn kết luận của những lượt trước vẫn được giữ trong báo cáo. Một lượt verify qua không xác định hoặc giải quyết nguyên nhân gốc của EBUSY/tooltip.

Không bật tự merge; không dismiss review CHANGES_REQUESTED.
