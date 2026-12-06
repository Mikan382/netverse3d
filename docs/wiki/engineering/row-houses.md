# Nhà ống có thể tích — #181

Đợt khối xám của #181, theo REQ-039/REQ-042 và ADR-0018/0019/0044. Chưa được duyệt khối xám, vật liệu, chi tiết hoặc ánh sáng. Không coi ảnh lab hay pipeline xanh là nghiệm thu công trình.

## Nguồn và công thức

PR #198 của Bảo cung cấp các module mặt tiền trong `street-parts.glb`; giữ nguyên đóng góp và hình học này. Phần bổ sung ở `pipeline/make_house_shell.py` tạo `source/house-shell.blend`, xuất thành `house-shell.glb`: thân, hông, lưng và mái phủ lô. Không dựng lại các mặt tiền đã có hoặc sửa tay GLB.

`runtime/street-grid.mjs` giữ phép tính ô/lô dùng chung. `runtime/house-plan.mjs:housePlan` tạo placements; `street-look.mjs:facadePlacements` và bộ khối xám trong lab đều dùng công thức này thông qua planner khối phố. Không thêm scene builder hoặc đổi schema city-map/block.

Thông số theo nguồn hiện có:

| Đại lượng          | Giá trị          | Nguồn                    |
| ------------------ | ---------------- | ------------------------ |
| Ô phố              | 4 m              | REQ-039, street-grid     |
| Lô                 | 2 × 2 ô, 8 × 8 m | REQ-039, street-block.v1 |
| Nhịp tầng          | 3,8 m            | street-look/hero_facade  |
| Bề dày tường       | 0,3 m            | hero_facade.WALL_DEPTH   |
| Sàn mái bằng       | 0,24 m           | build_roof_b             |
| Cao tường chắn mái | 0,7 m            | build_roof               |

Mặt tiền lùi nửa bề dày tường (0,15 m) so với tim mép lô cũ để bề mặt tường ngoài nằm đúng biên lô. Các mái đua, ban công và thiết bị vốn có vẫn là chi tiết nhô ra trước. Thân lô giữ 8 × 8 m; không dùng bounding box gồm mái đua để suy ra kích thước lô.

## Tiếp giáp giữa nhà

Các biến thể thân `a/b/c/d` lần lượt có cả hai hông, chỉ hông phải, chỉ hông trái hoặc không có hông lộ ngoài. Planner xét lô liền kề và số tầng: phần kín giữa hai nhà không lặp hai mặt ngoài; phần cao hơn nhà bên vẫn có hông. Lô empty không che mất hông nhà bên.

Mái có hai kiểu mối nối: `a–d` nối với mặt tiền mái a; `e–h` nối với mái b có bản sàn sâu 1,28 m. Phần mới bắt đầu ở mép cấu tạo hiện có, thay vì chồng lên sàn mái cũ hoặc dùng offset rất nhỏ để giấu Z-fighting.

Block cũ vẫn dùng các trường `lots`, `facing`, `storeys`, `roof` và `variants`. Bỏ `storeys` giữ mặc định một tầng lầu; mảng rỗng vẫn là nhà một tầng. Thay đổi hình học có chủ đích: lô shop nay có phần vỏ hoàn chỉnh, không chỉ mặt tiền. Lô empty và đồ trước lô giữ hành vi cũ.

## Kiểm khối xám

Mở `library/lab.html?set=Nhà%20ống%20hoàn%20chỉnh%20—%20khối%20xám%20%23181&spin=0`. Dãy thử dùng 3, 2 và 1 tầng, trong phạm vi dữ liệu đã có; đoạn đường phía trước và cạnh bên đánh dấu nhà góc. Chọn Trước, Sau, Bên, Trên hoặc Chéo. Góc low đặt camera cao 1,65 m. Nhân vật tham chiếu được đưa sang phía đang kiểm để không bị căn nhà che khuất.

Khối nhà dùng vật liệu xám chuẩn có sẵn ở `lighting-bench.mjs`; nhân vật giữ dáng/diện mạo đã có. Lượt này chỉ xin duyệt hình khối và tỷ lệ. Chưa làm lớp vật liệu, chi tiết mới hoặc ánh sáng mới. K11/K12/K23 được nhắc trong comment #181/#662 cần người sở hữu đối chiếu và bổ sung vào thân hợp đồng nếu chưa được phủ; không coi comment là một AC mới đã hoàn tất.

Test ray trên GLB thật lấy mẫu các mặt trước/hông/lưng và mái cho nhà 1–3 tầng, bốn hướng, hai kiểu mái. Kiểm mặt trùng dùng bộ coplanar hiện có, không nới dung sai. Dãy khác tầng kiểm thêm hông nhô cao hơn nhà bên. Đây là kiểm hình học có lấy mẫu, không thay thế duyệt quay vòng bằng mắt.

Ảnh chụp bằng Chrome từ chính GLB của đợt khối xám, không phải ảnh đích hoặc ảnh sinh minh hoạ:

![Góc chéo, dãy ba nhà và nhân vật](./row-houses/iso.png)

Các góc còn lại: [trước](./row-houses/front.png), [hông](./row-houses/side.png), [sau](./row-houses/back.png), [trên](./row-houses/top.png), [cao độ người đi bộ](./row-houses/low.png). [Video quay vòng khối xám](./row-houses/turntable.webm) dài 20 giây. Chỉ phần nhà dùng vật liệu xám; đường, vỉa hè và nhân vật giữ vật liệu nền hiện có.

[Ảnh consumer phố đêm](./row-houses/street-night.png) dùng block `hem-mau` không đổi schema, có nhân vật, vật liệu và ánh sáng hiện hành. Chrome không báo lỗi JavaScript. Bộ đếm pass cảnh ở thời điểm chụp là 55.449 tam giác và 104 lời gọi vẽ, gồm xe, nhân vật, bot và đường, không gồm hậu xử lý; không so trực tiếp số này với phép đếm riêng ba nhà. Ảnh này kiểm đường tải/bộ ghép, chưa xác nhận lớp vật liệu và ánh sáng mới đạt AC-4.

Đối chiếu mỹ thuật ở bước này:

| Mã         | Bằng chứng / giới hạn                                                                                  |
| ---------- | ------------------------------------------------------------------------------------------------------ |
| Q1, Q2     | Khối xám 8 × 8 m, dãy 3/2/1 tầng đưa duyệt riêng; chưa duyệt các lớp sau                               |
| Q3, Q4     | Ảnh các góc và nhân vật có sẵn; chờ comment duyệt, không tự merge                                      |
| H1, H2, H7 | Giữ chiều sâu khung, cửa, ban công và mái đua từ module của PR #198; ảnh không thay thế duyệt chi tiết |
| H3         | Test mặt trùng và kín khối; phần cấu tạo nẹp/máng mới còn chờ lớp chi tiết                             |
| H4         | Ảnh/quay vòng thể hiện dãy khác tầng; không áp tiêu chí nhận diện landmark H6                          |
| H5         | Vỏ mới đang là khối xám; vát cạnh ở tầm gần chưa nghiệm thu                                            |
| V1–V4      | Chưa nghiệm thu vật liệu, biến thiên và hao mòn của hông/lưng/mái mới                                  |
| B1         | Có khác tầng và kiểu mái trong fixture; chưa nghiệm thu biến thể vật liệu                              |
| B2–B5      | Giữ cảnh phố cũ để kiểm consumer; bố cục cả khu thuộc #256                                             |
| A1–A8      | Tái dùng ánh sáng hiện hành để kiểm cảnh; chưa nghiệm thu lớp ánh sáng cho công trình hoàn thiện       |

## Đo và giới hạn kết luận

Chạy `node packages/game-assets/tools/measure-houses.mjs`. Công cụ đọc GLB thật, cộng tam giác từng part theo placements, đếm primitive trước/sau instancing theo kit/part, không cộng nhân vật, đường, nền lab, LOD ẩn hoặc hậu xử lý.

Ba nhà của fixture: 4.416 + 2.894 + 1.838 = **9.148 tam giác**; **47** primitive submissions khi nhân bản, **17** nhóm primitive nếu instancing. Đây là phép đếm nguồn trước frustum culling, chưa phải đo FPS hoặc kết luận hiệu năng thiết bị. Bộ đếm tổng lab còn có nhân vật/nền và không dùng để tính riêng công trình.

[Số đo nguồn](./row-houses/source-measurements.json) tách khỏi [số đo renderer](./row-houses/renderer-measurements.json). Hai lượt Chrome headless/SwiftShader ở 1.400 × 850, cùng block `hem-mau`, trời tạnh, tắt xoay: pass cảnh ở chế độ clones có 120 calls/54.121 tam giác, instanced có 104 calls/55.449 tam giác. Đây là hai thời điểm của cảnh có xe và bot đang chạy, không phải hai khung hình đồng bộ; không dùng chênh lệch đó để kết luận FPS hoặc chi phí cố định của riêng nhà.

Trần kiểm của module thân lấy từ `street-parts.storey.maxTriangles = 1000`, module mái lấy từ `street-parts.roof.maxTriangles = 700`; không tăng trần đã có. Đối chiếu ngân sách khu tham chiếu 250.000 tam giác của #239, không dùng chi phí riêng ba nhà để xác nhận cả khu hay một thiết bị đạt ngân sách. Mật độ lightmap tiếp tục theo pipeline hiện hành; chuẩn hoá mật độ thuộc #237.

## Trạng thái nghiệm thu

| Phần | Bằng chứng kỹ thuật hiện có                                         | Phần còn chờ                                                             |
| ---- | ------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| AC-1 | Công thức, bounds/ray, ảnh và quay vòng                             | Chủ dự án duyệt khối xám                                                 |
| AC-2 | Dãy khác tầng, ray và kiểm mặt trùng GLB                            | Duyệt các mối ghép qua ảnh/quay vòng                                     |
| AC-3 | Lab/planner chung nguồn, test block cũ                              | Nghiệm thu trực quan consumer                                            |
| AC-4 | Chưa thực hiện lớp hoàn thiện mới                                   | Khối xám được duyệt rồi mới sang vật liệu, chi tiết và ánh sáng          |
| AC-5 | Generate/export/check/đo và verify được ghi theo từng lượt trong PR | Không ghi đạt nếu lệnh chưa qua hoặc còn bỏ qua/chưa chạy cần nghiệm thu |

PR giữ draft ở bước khối xám; chỉ merge sau khi đủ mọi AC và có comment duyệt theo ADR-0044. Không bật tự merge.
