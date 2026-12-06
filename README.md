# Bằng chứng City Catalog #243

Ngày kiểm: 2026-12-06, Asia/Saigon. Mã nguồn: `aa891afe26ec7a45cc79b8c8b68cec165fdd06e3`, dựa trên staging `4b6d0ff28feca404a3df143515cc1eeb1786a2d6`.

Bản đồ: `packages/game-assets/city-maps/khu-mau.json`, Git blob `a3b4807b4478ff9878aa8afccac09ec10b0d3d2a`. Map, block, model và builder không bị sửa trong #243.

Ảnh dùng mô hình GLB thật đã tải qua Git LFS, Chrome headless, SwiftShader. Viewer dùng ánh sáng studio chung và vật liệu nguồn do `buildDistrict` trả về; chưa thêm recipe/mặt tiền hay nghiệm thu mỹ thuật của map #256. Đây không phải phép đo FPS trên GPU hoặc điện thoại thật.

- `top.png`: mở Thành phố qua thanh mục, toàn khu từ trên, bảng tổng 299 placements, 32 loại thành phần và 119.382 tam giác. Pass cảnh ghi 48 draw call.
- `walk.png`: chế độ đi bộ, cao mắt 1,65 m; giữ chuột thành công, phím W đổi vị trí camera.
- `catalog-link.png`: bấm dòng `street-parts.glb / road_c`, catalog tải xong và chỉ hiện đúng món đó.
- `unknown-map.png`: map không tồn tại báo lỗi HTTP 404, ẩn viewer và bảng kết quả.
- `mobile.png`: viewport 390 × 844, góc trên điều chỉnh theo tỷ lệ khung nhìn. Không phải kiểm gameplay cảm ứng hoặc đo hiệu năng điện thoại.
- `browser-evidence.json`: số liệu và danh sách thành phần thu trực tiếp từ browser; không có lỗi JavaScript trong lượt kiểm.

Ngân sách tham chiếu: `CITY_PERFORMANCE_BUDGET.zoneTriangles = 250000`, nguồn #239 và `docs/wiki/engineering/performance-budget.md`. Tam giác tính từ hình học từng món GLB, cộng mesh con rồi nhân số lần đặt. Ngân sách tổng chỉ đối chiếu theo số district; không chứng minh từng zone hoặc thiết bị đạt ngân sách. Pending bị loại khỏi tổng; fixture riêng đã kiểm pending hợp lệ do builder trả về.

Kiểm vòng đời/lỗi dùng test trong `tools/library-city.test.mjs`: map vắng, thành phần chưa đăng ký, model bắt buộc lỗi, đổi map khi loader còn chờ, nguồn trả về muộn, mở lại sau đóng và hai consumer dùng chung nguồn.
