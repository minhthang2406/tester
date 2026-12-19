# Test case thủ công Epic 2: Trang chủ

> Cập nhật: 26/10/2026 · Chủ sở hữu: Tester
> Nguồn: `_bmad-output/planning-artifacts/epics/epic-2-trang-chu.md` (định nghĩa mã yêu cầu: `_bmad-output/planning-artifacts/epics/index.md`)

## 1. Phạm vi

Kiểm 4 story của Epic 2:

| Story | Nội dung |
|---|---|
| 2.1 | Web nhận thay đổi thời gian thực qua SSE (luồng sự kiện từ server tới trình duyệt) |
| 2.2 | Trạng thái camera hai trục (kết nối, chế độ vận hành) và webhook Ant Media |
| 2.3 | Ba card thống kê trên Trang chủ |
| 2.4 | Bảng camera trên Trang chủ |

Không kiểm trong đợt này (đã tách, chờ SRS D1.1-01 danh mục camera và D1.2-05 gán camera):

- Cột Nôi - Phòng, Thông tin mẹ, Bé được gán, Tài khoản người thân, Tác vụ của bảng camera. Test case chỉ kiểm các cột này không xuất hiện.
- Liên kết trên Tên camera. Tên camera hiện chữ thường.
- API đặt chế độ Bảo trì (thuộc D1.1-01). Trong epic này chế độ Bảo trì chỉ đọc; dữ liệu Bảo trì do Dev chuẩn bị trong DB.
- Mọi test case của Epic 1. Epic 1 chỉ là tiền điều kiện: đăng nhập Google, mã quyền, lệnh CLI khóa, xóa tài khoản, lệnh CLI cấp Super Admin.

Một số AC là yêu cầu cấu trúc code hoặc test tự động. Test case của các AC này ghi "Đọc code" hoặc "Xem CI" ở bước thực hiện; Tester kiểm cùng người review code.

## 2. Môi trường và dữ liệu chuẩn bị

### 2.1. Môi trường

- Web quản trị môi trường test, gốc URL ký hiệu `<WEB>`.
- Chrome bản mới làm trình duyệt chính. Firefox 105 trở lên và Safari 15 trở lên cho test case tương thích SSE.
- Cửa sổ trình duyệt rộng từ 1440px.
- Hai hồ sơ trình duyệt hoặc hai trình duyệt khác nhau để giữ hai phiên song song.
- HTTP client (curl, Postman hoặc Bruno) chạy trên máy trong dải IP nội bộ cấu hình cho webhook, và một máy ngoài dải.
- Quyền chạy lệnh trong container API (`docker compose exec api ...`) và xem log API (`docker compose logs -f api`).
- Quyền đọc DB môi trường test, chỉ đọc.

Giá trị đã chốt:

| Mục | Giá trị |
|---|---|
| Webhook Ant Media | `POST <WEB>/api/webhooks/media`, vùng công khai |
| Header secret webhook | `X-Momora-Webhook-Secret`. Thiếu hoặc sai: 401. IP nguồn ngoài dải: 403 |
| Thứ tự webhook | So theo thời điểm sự kiện trong payload. Payload không có thời điểm sự kiện thì API dùng thời điểm nhận và không kiểm thứ tự |
| Header nền | `X-Momora-Background: 1`, gắn vào request SSE |
| Làm mới dự phòng | `refetchInterval` cho query thống kê và query bảng camera, mặc định 60 giây |
| Thời hạn nghỉ | Mặc định không giới hạn. Phiên vẫn hết hạn tuyệt đối sau 24 giờ |

Thông tin cần Dev cung cấp trước khi kiểm (không ghi giá trị secret, token vào phiếu kiểm):

| Mục | Nội dung |
|---|---|
| Giá trị secret | Lấy từ người quản lý môi trường |
| Dải IP | Dải IP nguồn được phép gửi webhook ở môi trường test |
| Payload mẫu | Mẫu payload Ant Media bắt đầu, kết thúc stream; một mẫu có thời điểm sự kiện, một mẫu không có |
| Thời hạn token | Môi trường test đặt access token sống ngắn (đề xuất 2 phút) cho test case hết hạn token |
| Lệnh CLI | Tên lệnh khóa, mở khóa, xóa tài khoản và cấp Super Admin theo tài liệu triển khai Epic 1 |
| Thao tác dữ liệu | Cách xóa camera và cách thêm tài khoản khách hàng giả lập có phát sự kiện (đợt này chưa có màn) |
| Lệnh đặt lại dữ liệu | Lệnh seed lại bộ dữ liệu mục 2.3 đến 2.5 |

### 2.2. Thao tác dùng chung

| Ký hiệu | Cách làm |
|---|---|
| W-ON(s) | HTTP client gửi `POST <WEB>/api/webhooks/media` từ máy trong dải IP, header `X-Momora-Webhook-Secret` đúng, payload mẫu báo bắt đầu stream với `streamId` = s, thời điểm sự kiện là thời điểm hiện tại |
| W-OFF(s) | Như W-ON, payload báo kết thúc stream |
| W-ON(s, T), W-OFF(s, T) | Như trên, thời điểm sự kiện trong payload là T |
| SSE-xem | DevTools > Network, lọc `events`, chọn request `/api/events`, mở tab EventStream |
| SSE-thô | `curl -N -i -H "Authorization: Bearer <token>" <WEB>/api/events`. Token chép từ header request `/api/me` trong DevTools; không lưu token vào phiếu kiểm |
| Không tải lại trang | Network không có request loại document mới; vị trí cuộn, trang phân trang, số dòng đang chọn giữ nguyên |

### 2.3. Bộ camera giả lập (25 camera)

Mã thiết bị hiện ở dòng phụ cột Tên camera là `streamId`.

| Camera | Mã thiết bị | Kết nối | Chế độ | Trạng thái hiển thị |
|---|---|---|---|---|
| Camera Thử 01 | `stream-test-01` | trực tuyến | bình thường | Hoạt động |
| Camera Thử 02 | `stream-test-02` | ngoại tuyến | bình thường | Không hoạt động |
| Camera Thử 03 | `stream-test-03` | trực tuyến | bảo trì | Bảo trì |
| Camera Thử 04 | `stream-test-04` | ngoại tuyến | bảo trì | Bảo trì |
| Camera Thử 09, 17, 24 | `stream-test-09`, `-17`, `-24` | ngoại tuyến | bình thường | Không hoạt động |
| Camera Thử 12 | `stream-test-12` | trực tuyến | bảo trì | Bảo trì |
| Camera Thử 05 đến 08, 10, 11, 13 đến 16, 18 đến 23, 25 (17 camera) | `stream-test-NN` | trực tuyến | bình thường | Hoạt động |

Tổng: 18 Hoạt động, 4 Không hoạt động, 3 Bảo trì.

Thứ tự bảng mong đợi ở 10 dòng mỗi trang (Không hoạt động trước, rồi tên A→Z theo collation tiếng Việt, không phân biệt hoa thường, trùng tên thì theo mã thiết bị):

| Trang | Camera |
|---|---|
| 1 | 02, 09, 17, 24, 01, 03, 04, 05, 06, 07 |
| 2 | 08, 10, 11, 12, 13, 14, 15, 16, 18, 19 |
| 3 | 20, 21, 22, 23, 25 |

Bộ dữ liệu rỗng: môi trường test không có camera nào. Dùng cho test case trạng thái rỗng.

Bộ sắp xếp (15 camera, thay bộ chuẩn khi chạy test case sắp xếp): tên có dấu, khác hoa thường, có tên trùng. Thứ tự liệt kê dưới đây là thứ tự mong đợi khi chọn 20 dòng.

| STT | Camera | Mã thiết bị | Trạng thái hiển thị | Điểm cần kiểm |
|---|---|---|---|---|
| 1 | Cổng Chính | `stream-sx-14` | Không hoạt động | Nhóm Không hoạt động đứng đầu |
| 2 | Đồi Thông | `stream-sx-13` | Không hoạt động | Trong nhóm vẫn theo tên: C trước Đ |
| 3 | an khang | `stream-sx-12` | Hoạt động | Chữ thường không bị xếp sau chữ hoa |
| 4 | Ăng Ten | `stream-sx-11` | Hoạt động | A trước Ă |
| 5 | Ấm Áp | `stream-sx-10` | Hoạt động | Ă trước Â; bỏ dấu sẽ sai thứ tự |
| 6 | bình minh | `stream-sx-08` | Hoạt động | Trùng tên khi không phân biệt hoa thường: theo mã |
| 7 | Bình Minh | `stream-sx-09` | Hoạt động | Như trên |
| 8 | Cầu Thang | `stream-sx-16` | Bảo trì | Bảo trì xếp theo tên cùng nhóm Hoạt động |
| 9 | Dương Liễu | `stream-sx-07` | Hoạt động | D trước Đ; bỏ dấu sẽ sai thứ tự |
| 10 | Đông Hà | `stream-sx-06` | Hoạt động | |
| 11 | Em Bé | `stream-sx-05` | Hoạt động | E trước Ê |
| 12 | Êm Đềm | `stream-sx-04` | Hoạt động | |
| 13 | Ốc Đảo | `stream-sx-03` | Hoạt động | Ô sau E, Ê |
| 14 | yên bình | `stream-sx-02` | Hoạt động | "y" thường đứng trước "Z" hoa |
| 15 | ZEN | `stream-sx-01` | Hoạt động | Chữ hoa toàn bộ |

### 2.4. Tài khoản khách hàng giả lập

| Tài khoản | Loại | Trạng thái |
|---|---|---|
| Khách Thử 01, 02, 03 (`kh-t01@example.test` đến `kh-t03@example.test`) | Tài khoản chính | Hoạt động |
| Khách Thử 04 (`kh-t04@example.test`) | Tài khoản chính | Không phải Hoạt động |
| Khách Thử 05, 06 (`kh-t05@example.test`, `kh-t06@example.test`) | Tài khoản phụ, liên kết Khách Thử 01 | Hoạt động |

Card Tài khoản khách hàng mong đợi: 03.

### 2.5. Tài khoản nhân viên theo bộ mã quyền

Email dùng tên miền test cấu hình riêng, ký hiệu `<MIEN_TEST>`. Vai trò chỉ có một mã quyền do Dev seed (chưa có màn Quản lý vai trò).

| Ký hiệu | Email | Vai trò, mã quyền |
|---|---|---|
| NV-SA | `nv-sa@<MIEN_TEST>` | Super Admin, cấp bằng lệnh CLI |
| NV-CAM | `nv-cam@<MIEN_TEST>` | Chỉ `camera.camera.view` |
| NV-KH | `nv-kh@<MIEN_TEST>` | Chỉ `identity.customer-account.view` |
| NV-0 | `nv-0@<MIEN_TEST>` | Chưa có vai trò |
| NV-TAM | `nv-tam@<MIEN_TEST>` | Chỉ `camera.camera.view`; dùng cho test khóa, xóa, gỡ quyền |

Trước mỗi test case, dữ liệu ở trạng thái chuẩn mục 2.3 đến 2.5, trừ khi tiền điều kiện ghi khác. Test case làm đổi dữ liệu thì chạy lệnh đặt lại dữ liệu sau khi kiểm.

## 3. Quy ước đánh số AC

AC trong file epic chưa có số. Trong từng story, AC đánh số theo thứ tự khối **Given**: khối Given đầu tiên là AC1, khối kế tiếp là AC2. Các dòng "And" ngay sau một khối Given thuộc AC đó. Khối "And" đứng riêng ở cuối story (không có Given đi trước) tính là AC cuối của story.

Cột "AC liên quan" ghi số AC trong story của bảng đó. Tham chiếu AC của story khác ghi kèm số story, ví dụ "2.3 AC3".

## 4. Story 2.1: Web nhận thay đổi thời gian thực qua SSE

| AC | Nội dung |
|---|---|
| AC1 | Danh mục sự kiện SSE trong `packages/contracts`, tách khỏi `EVENTS`; mỗi sự kiện có mã quyền nhận, tag tài nguyên; payload chỉ chứa id |
| AC2 | `GET /api/events` giữ luồng, heartbeat không quá 25 giây, đóng tại hạn access token, không token hoặc token sai nhận 401 |
| AC3 | Kiểm quyền theo từng sự kiện lúc gửi; `permissions.changed` chỉ tới tài khoản liên quan; `session.revoked` chỉ tới phiên liên quan rồi đóng luồng |
| AC4 | Khóa, xóa tài khoản phát `session.revoked`; cấp vai trò phát `permissions.changed` |
| AC5 | Web làm mới query theo tag; `permissions.changed` làm mới `/me`; `session.revoked` về màn Đăng nhập; 401 thì làm mới token rồi kết nối lại; request SSE gắn `X-Momora-Background: 1` |
| AC6 | Kết nối lại thì làm mới mọi query đang hiển thị; query thống kê và query bảng camera có `refetchInterval` dự phòng, mặc định 60 giây |
| AC7 | Nginx: location riêng cho `/api/events`, tắt buffering, gzip, timeout đọc dài hơn heartbeat, giữ header bảo mật |

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-2.1-01 | Web | Code của story đã merge | 1. Đọc code: mở `packages/contracts`, tìm danh mục sự kiện SSE.<br>2. So với danh mục sự kiện outbox `EVENTS`. | Danh mục SSE là danh mục riêng, không nằm trong `EVENTS`. Có đủ 5 sự kiện: `camera.changed`, `customer-account.changed`, `view-grant.changed`, `permissions.changed`, `session.revoked`. Mỗi sự kiện khai báo mã quyền nhận và tag tài nguyên. | AC1 |
| TC-2.1-02 | Web | NV-SA đăng nhập, mở Trang chủ, SSE-xem | 1. W-OFF(`stream-test-01`).<br>2. Mở dữ liệu sự kiện mới trong EventStream. | Có một sự kiện `camera.changed`. Dữ liệu sự kiện chỉ có id camera; không có tên, `streamId`, trạng thái. | AC1 |
| TC-2.1-03 | Web | NV-SA đăng nhập; token còn hạn trên 3 phút | 1. Chạy SSE-thô.<br>2. Không gây thay đổi dữ liệu. Ghi thời điểm từng dòng heartbeat trong 2 phút. | Phản hồi 200, `Content-Type: text/event-stream`. Luồng giữ mở. Khoảng cách hai heartbeat liên tiếp không quá 25 giây. | AC2 |
| TC-2.1-04 | Web | Không | 1. HTTP client gửi `GET <WEB>/api/events` không có header `Authorization`.<br>2. Gửi lại với token sai chữ ký (sửa ký tự cuối của token hợp lệ).<br>3. Gửi lại với token đã hết hạn. | Cả ba lần nhận 401 dạng Problem Details. Không mở luồng. | AC2 |
| TC-2.1-05 | Web | Môi trường đặt token sống ngắn; NV-SA vừa đăng nhập | 1. Đọc claim `exp` của token bằng công cụ giải mã chạy trên máy (không dán token lên trang web ngoài).<br>2. Chạy SSE-thô, giữ tới quá thời điểm `exp`. | API đóng luồng tại thời điểm `exp` (lệch vài giây). curl kết thúc. | AC2 |
| TC-2.1-06 | Web | NV-CAM ở trình duyệt A, NV-KH ở trình duyệt B, cả hai mở Trang chủ, SSE-xem ở cả hai | 1. W-OFF(`stream-test-01`). | A nhận `camera.changed`. B không nhận sự kiện nào. | AC3 |
| TC-2.1-07 | Web | NV-TAM mở Trang chủ, SSE-xem; Dev gỡ `camera.camera.view` khỏi vai trò NV-TAM trong DB sau khi luồng đã mở | 1. Giữ nguyên luồng, không tải lại trang.<br>2. W-OFF(`stream-test-01`). | NV-TAM không nhận `camera.changed`, dù luồng mở lúc còn quyền. | AC3 |
| TC-2.1-08 | Web | NV-0 ở trình duyệt A, NV-CAM ở trình duyệt B, cả hai mở Trang chủ, SSE-xem ở cả hai | 1. Trong container API, chạy lệnh CLI cấp Super Admin cho NV-0. | A nhận `permissions.changed`. B không nhận. | AC3, AC4 |
| TC-2.1-09 | Web | NV-TAM đăng nhập ở trình duyệt A và trình duyệt B (hai phiên); NV-CAM ở trình duyệt C; SSE-xem ở cả ba | 1. Trong container API, chạy lệnh CLI khóa NV-TAM theo email. | A và B nhận `session.revoked`, sau đó luồng `/api/events` của A và B đóng. C không nhận sự kiện, luồng của C vẫn mở. | AC3, AC4 |
| TC-2.1-10 | Web | NV-TAM mở Trang chủ, SSE-xem | 1. Trong container API, chạy lệnh CLI xóa NV-TAM. | NV-TAM nhận `session.revoked`, luồng đóng. | AC4 |
| TC-2.1-11 | Web | NV-SA mở Trang chủ, DevTools tab Network | 1. W-OFF(`stream-test-01`).<br>2. Xem các request sau sự kiện `camera.changed`. | Web gọi lại API thống kê và API danh sách camera. Không tải lại trang. | AC5 |
| TC-2.1-12 | Web | NV-0 mở Trang chủ: có lời chào, thông báo chưa phân quyền; Sidebar chỉ có logo, khối người dùng, Đăng xuất | 1. Trong container API, chạy lệnh CLI cấp Super Admin cho NV-0.<br>2. Quan sát màn hình, không thao tác. | Web gọi lại `/api/me`. Không tải lại trang: thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." biến mất; Sidebar hiện Quản lý tài khoản, Quản lý vai trò, Quản lý camera; Trang chủ hiện ba card và khu Danh sách camera. | AC5 |
| TC-2.1-13 | Web | NV-TAM mở Trang chủ ở hai tab cùng trình duyệt | 1. Trong container API, chạy lệnh CLI khóa NV-TAM.<br>2. Ở một tab, mở lại `<WEB>/`.<br>3. Đăng nhập lại bằng NV-TAM. | Bước 1: cả hai tab chuyển về màn Đăng nhập. Bước 2: Web chuyển về `/sign-in`, không hiện dữ liệu Trang chủ. Bước 3: dòng thông báo "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên." | AC5 |
| TC-2.1-14 | Web | Môi trường đặt token sống ngắn; NV-SA mở Trang chủ, DevTools tab Network | 1. Để trang mở qua thời điểm hết hạn token, không thao tác.<br>2. Khi luồng `/api/events` mới đã mở, W-OFF(`stream-test-01`). | Bước 1: luồng cũ kết thúc khi token hết hạn. Web gọi `/api/auth/refresh` đúng một lần rồi mở luồng `/api/events` mới; header `Authorization` của luồng mới mang token mới. Người dùng vẫn ở Trang chủ, không có thông báo lỗi. Bước 2: sự kiện tới luồng mới, card cập nhật. | AC5, AC2 |
| TC-2.1-15 | Web | Môi trường đặt token sống ngắn; NV-SA mở Trang chủ | 1. DevTools > Application > Cookies: xóa refresh cookie `__Host-`.<br>2. Chờ token hết hạn. | Kết nối lại `/api/events` nhận 401; `/api/auth/refresh` nhận 401. Web xóa access token, chuyển về `/sign-in?returnTo=/`. Web không gọi lặp `/api/events` hoặc `/api/auth/refresh`. | AC5 |
| TC-2.1-16 | Web | NV-SA mở Trang chủ, DevTools tab Network | 1. Chọn request `/api/events`, xem Request Headers.<br>2. Chọn request `/api/me` do người dùng tải trang, xem Request Headers. | Bước 1: có `Authorization` và `X-Momora-Background: 1`. Bước 2: không có `X-Momora-Background`. | AC5 |
| TC-2.1-17 | Web | Môi trường không đặt thời hạn nghỉ (mặc định không giới hạn); môi trường đặt token sống ngắn; NV-SA mở Trang chủ | 1. Để trang mở 30 phút, không thao tác. Luồng SSE kết nối lại qua nhiều lần hết hạn token.<br>2. Bấm một mục menu. | Bước 1: người dùng vẫn ở Trang chủ, không bị chuyển về màn Đăng nhập. Bước 2: mở đúng màn đích, không nhận 401. | AC5 |
| TC-2.1-18 | Web | NV-SA mở Trang chủ trên Firefox 105 trở lên, rồi lặp lại trên Safari 15 trở lên | 1. W-OFF(`stream-test-01`).<br>2. W-ON(`stream-test-01`). | Trên cả hai trình duyệt: card và badge Camera Thử 01 đổi theo từng bước, không tải lại trang. | AC5 |
| TC-2.1-19 | Web | NV-SA mở Trang chủ, DevTools tab Network | 1. Tắt mạng máy kiểm (Wi-Fi hoặc cáp).<br>2. Từ máy khác trong dải IP: W-OFF(`stream-test-01`), W-ON(`stream-test-02`).<br>3. Sau khoảng 60 giây, bật lại mạng. | Web tự mở lại `/api/events`, người dùng không phải thao tác. Ngay sau khi nối lại, Web gọi lại mọi query đang hiển thị (thống kê, danh sách camera, `/api/me`). Camera Thử 01 hiện "Không hoạt động", Camera Thử 02 hiện "Hoạt động"; card đúng số. Không tải lại trang. | AC6 |
| TC-2.1-20 | Web | NV-SA mở Trang chủ, DevTools tab Network | 1. Chạy `docker compose restart api`.<br>2. Trong lúc API khởi động lại, Dev đổi kết nối Camera Thử 05 sang ngoại tuyến trong DB.<br>3. Chờ API chạy lại. | Web tự kết nối lại `/api/events`, gọi lại mọi query đang hiển thị. Camera Thử 05 hiện "Không hoạt động"; card Camera không hoạt động tăng 1. | AC6 |
| TC-2.1-21 | Web | Cấu hình `refetchInterval` để mặc định; NV-SA mở Trang chủ, DevTools tab Network | 1. DevTools > Network request blocking: chặn mẫu `*/api/events*`, tải lại trang.<br>2. Theo dõi Network trong 3 phút, không thao tác.<br>3. Từ HTTP client: W-OFF(`stream-test-01`). Chờ tối đa 60 giây. | Bước 2: API thống kê và API danh sách camera tự gọi lại khoảng 60 giây một lần. `/api/me` không gọi lại định kỳ. Bước 3: trong 60 giây, card và badge Camera Thử 01 cập nhật dù không có SSE. | AC6 |
| TC-2.1-22 | Web | Dev đổi cấu hình `refetchInterval` thành 20 giây; NV-SA mở Trang chủ, chặn `*/api/events*` như TC-2.1-21 | 1. Theo dõi Network trong 1 phút. | API thống kê và API danh sách camera tự gọi lại khoảng 20 giây một lần. | AC6 |
| TC-2.1-23 | Web | NV-SA đăng nhập | 1. Chạy SSE-thô có thêm `-H "Accept-Encoding: gzip"`.<br>2. Xem header phản hồi. | Không có `Content-Encoding: gzip`. Có đủ `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`. | AC7 |
| TC-2.1-24 | Web | NV-SA đăng nhập, SSE-thô đang chạy | 1. W-OFF(`stream-test-01`). | Sự kiện `camera.changed` hiện trong curl ngay sau khi webhook trả về, không phải chờ tới heartbeat kế tiếp hay tới khi đóng luồng. | AC7 |
| TC-2.1-25 | Web | Môi trường dùng thời hạn token mặc định; NV-SA vừa đăng nhập | 1. Chạy SSE-thô.<br>2. Giữ ít nhất 3 phút, không gây sự kiện nào. | Nginx không cắt luồng; không có 502, 504. Luồng chỉ đóng khi token hết hạn. | AC7 |

## 5. Story 2.2: Trạng thái camera hai trục và webhook Ant Media

| AC | Nội dung |
|---|---|
| AC1 | Migration thêm trạng thái kết nối (mặc định ngoại tuyến), chế độ vận hành (mặc định bình thường), thời điểm đổi trạng thái kết nối |
| AC2 | Một hàm suy trạng thái hiển thị từ hai trục; enum trong `contracts`; test phủ 4 tổ hợp |
| AC3 | `POST /api/webhooks/media` kiểm `X-Momora-Webhook-Secret` (thiếu, sai: 401) và IP nguồn (ngoài dải: 403), không ghi gì; adapter chuyển payload; chỉ ghi trạng thái kết nối; `streamId` lạ trả 2xx kèm log cảnh báo |
| AC4 | Phát `camera.changed` khi trạng thái hiển thị đổi; camera Bảo trì không phát; webhook trùng không đổi trạng thái; thời điểm sự kiện trong payload cũ hơn thời điểm đã ghi thì bỏ qua; payload không có thời điểm thì dùng thời điểm nhận, không kiểm thứ tự |
| AC5 | Thêm, xóa camera phát `camera.changed` |
| AC6 | Service đọc của `camera`: đếm theo trạng thái hiển thị, danh sách phân trang offset |

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-2.2-01 | Web | Migration của story đã chạy | 1. Xem cấu trúc bảng `camera` trong DB. | Có trạng thái kết nối (trực tuyến, ngoại tuyến), chế độ vận hành (bình thường, bảo trì), thời điểm đổi trạng thái kết nối. | AC1 |
| TC-2.2-02 | Web | Môi trường có camera tạo trước migration, chưa nhận webhook nào | 1. Chạy migration.<br>2. NV-SA mở Trang chủ. | Mọi camera có sẵn: kết nối ngoại tuyến, chế độ bình thường, badge "Không hoạt động". | AC1 |
| TC-2.2-03 | Web | NV-SA đăng nhập | 1. Thêm camera "Camera Thử 26", mã `stream-test-26` qua màn Thêm camera (`_staff/cameras/new`).<br>2. Mở Trang chủ, chọn 50 dòng. | Camera Thử 26 hiện badge "Không hoạt động". DB: ngoại tuyến, bình thường. | AC1 |
| TC-2.2-04 | Web | Bộ camera chuẩn | 1. Ghi thời điểm đổi trạng thái kết nối của Camera Thử 02 trong DB.<br>2. W-ON(`stream-test-02`).<br>3. Xem lại DB. | Trạng thái kết nối thành trực tuyến. Thời điểm đổi trạng thái kết nối mới hơn giá trị ở bước 1. | AC1 |
| TC-2.2-05 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ | 1. Chọn 50 dòng.<br>2. Xem badge Camera Thử 01 đến 04. | Camera Thử 01: "Hoạt động". Camera Thử 02: "Không hoạt động". Camera Thử 03: "Bảo trì". Camera Thử 04: "Bảo trì". | AC2 |
| TC-2.2-06 | Web | NV-SA mở Trang chủ, DevTools tab Network | 1. Xem response API danh sách camera.<br>2. Đọc code Web hiển thị badge. | Mỗi camera có trường trạng thái hiển thị, giá trị thuộc enum trong `contracts`. Badge khớp giá trị này. Code Web không đọc trạng thái kết nối hay chế độ vận hành để tự suy. | AC2 |
| TC-2.2-07 | Web | Code của story đã merge | 1. Xem CI: test của hàm suy trạng thái hiển thị. | Có test cho 4 tổ hợp: bình thường và trực tuyến, bình thường và ngoại tuyến, bảo trì và trực tuyến, bảo trì và ngoại tuyến. Test đạt. | AC2 |
| TC-2.2-08 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ | 1. W-ON(`stream-test-02`). | Webhook trả 2xx. Camera Thử 02 hiện "Hoạt động". | AC3 |
| TC-2.2-09 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ | 1. W-OFF(`stream-test-01`). | Webhook trả 2xx. Camera Thử 01 hiện "Không hoạt động". | AC3 |
| TC-2.2-10 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem | 1. Gửi W-ON(`stream-test-02`) với giá trị `X-Momora-Webhook-Secret` sai. | Nhận 401 dạng Problem Details. Camera Thử 02 vẫn "Không hoạt động". DB không đổi trạng thái kết nối, thời điểm đổi trạng thái. Không có `camera.changed`. | AC3 |
| TC-2.2-11 | Web | Như TC-2.2-10 | 1. Gửi W-ON(`stream-test-02`) không có header `X-Momora-Webhook-Secret`. | Như TC-2.2-10: 401, dữ liệu không đổi. | AC3 |
| TC-2.2-12 | Web | Như TC-2.2-10 | 1. Gửi W-ON(`stream-test-02`) với secret đúng phần đầu nhưng dài hơn một ký tự.<br>2. Gửi lại với secret ngắn hơn một ký tự.<br>3. Gửi lại với header có mặt nhưng giá trị rỗng. | Cả ba lần nhận 401, không có 500. Dữ liệu không đổi. | AC3 |
| TC-2.2-13 | Web | Như TC-2.2-10; máy gửi nằm ngoài dải IP (hoặc Dev tạm đổi dải cấu hình để loại IP máy kiểm) | 1. Gửi W-ON(`stream-test-02`) với secret đúng. | Nhận 403 dạng Problem Details. Dữ liệu không đổi. Không có `camera.changed`. | AC3 |
| TC-2.2-14 | Web | Như TC-2.2-13 | 1. Gửi W-ON(`stream-test-02`) với secret đúng, thêm header `X-Forwarded-For` mang một IP trong dải cho phép. | Vẫn nhận 403. API không tin IP do client tự khai. Dữ liệu không đổi. | AC3 |
| TC-2.2-15 | Web | NV-SA mở Trang chủ, SSE-xem; đang xem log API | 1. W-ON(`stream-khong-ton-tai`). | Webhook trả 2xx. Log API có dòng cảnh báo chứa `stream-khong-ton-tai`. Không camera nào đổi trạng thái. Không có `camera.changed`. Không có lỗi 5xx. | AC3 |
| TC-2.2-16 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ | 1. W-OFF(`stream-test-03`).<br>2. W-ON(`stream-test-04`).<br>3. Xem DB. | Cả hai webhook trả 2xx. Camera Thử 03 và 04 vẫn hiện "Bảo trì". DB: Camera Thử 03 ngoại tuyến, Camera Thử 04 trực tuyến; chế độ vận hành của cả hai vẫn là bảo trì. | AC3 |
| TC-2.2-17 | Web | Đã chạy TC-2.2-16 | 1. Dev đổi chế độ vận hành Camera Thử 03 và 04 về bình thường trong DB.<br>2. Tải lại Trang chủ. | Camera Thử 03 hiện "Không hoạt động", Camera Thử 04 hiện "Hoạt động", theo trạng thái kết nối đã ghi lúc bảo trì. | AC3, AC2 |
| TC-2.2-18 | Web | Code của story đã merge | 1. Đọc code adapter webhook và module `camera`. | Adapter nhận payload Ant Media, chuyển thành lệnh nội bộ gồm `streamId` và trực tuyến hoặc ngoại tuyến. Module `camera` không dùng kiểu dữ liệu payload Ant Media. | AC3 |
| TC-2.2-19 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem | 1. W-OFF(`stream-test-01`). | Có đúng một `camera.changed` với id Camera Thử 01. | AC4 |
| TC-2.2-20 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem, DevTools tab Network | 1. W-OFF(`stream-test-03`).<br>2. Chờ 30 giây. | Không có `camera.changed`. Web không gọi lại API thống kê, API danh sách camera. | AC4 |
| TC-2.2-21 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem | 1. W-OFF(`stream-test-01`).<br>2. Ghi thời điểm đổi trạng thái kết nối của Camera Thử 01 trong DB.<br>3. Gửi lại W-OFF(`stream-test-01`) giống hệt bước 1. | Bước 3 trả 2xx. Trạng thái và thời điểm đổi trạng thái không đổi so với bước 2. Chỉ có một `camera.changed` (từ bước 1). | AC4 |
| TC-2.2-22 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem | 1. W-ON(`stream-test-01`) khi Camera Thử 01 đang trực tuyến. | Webhook trả 2xx. Badge vẫn "Hoạt động". Không có `camera.changed`. | AC4 |
| TC-2.2-23 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem. T2 là thời điểm hiện tại, T1 sớm hơn T2 một phút | 1. W-OFF(`stream-test-01`, T2).<br>2. W-ON(`stream-test-01`, T1). | Bước 2 trả 2xx nhưng bị bỏ qua: Camera Thử 01 vẫn "Không hoạt động"; DB giữ ngoại tuyến và thời điểm T2. Chỉ có một `camera.changed` (từ bước 1). | AC4 |
| TC-2.2-24 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem | 1. W-OFF(`stream-test-01`, T1).<br>2. W-ON(`stream-test-01`, T2), T2 mới hơn T1. | Có hai `camera.changed`. Camera Thử 01 cuối cùng hiện "Hoạt động". DB ghi thời điểm T2. | AC4 |
| TC-2.2-25 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem. T3 là thời điểm hiện tại cộng 10 phút (giả lập đồng hồ máy chủ Ant Media chạy nhanh) | 1. W-OFF(`stream-test-01`, T3).<br>2. W-ON(`stream-test-01`) bằng payload mẫu không có thời điểm sự kiện.<br>3. Xem DB. | Bước 2 được áp dụng dù thời điểm nhận sớm hơn T3: Camera Thử 01 hiện "Hoạt động", có `camera.changed`. DB ghi thời điểm đổi trạng thái là thời điểm API nhận webhook bước 2. | AC4 |
| TC-2.2-26 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, SSE-xem | 1. W-OFF(`stream-test-02`) bằng payload không có thời điểm sự kiện, gửi hai lần liên tiếp. | Cả hai lần trả 2xx. Camera Thử 02 vẫn "Không hoạt động". Không có `camera.changed` vì trạng thái hiển thị không đổi. | AC4 |
| TC-2.2-27 | Web | NV-SA mở Trang chủ ở tab 1, SSE-xem; tab 2 mở màn Thêm camera | 1. Ở tab 2, thêm "Camera Thử 26", mã `stream-test-26`. | Sau khi lưu thành công, tab 1 nhận `camera.changed`. Card Camera không hoạt động từ 04 thành 05. | AC5 |
| TC-2.2-28 | Web | Như TC-2.2-27 | 1. Ở tab 2, bấm lưu khi bỏ trống tên camera (hoặc dữ liệu khác bị từ chối). | Lưu thất bại. Tab 1 không nhận `camera.changed`. | AC5 |
| TC-2.2-29 | Web | Dev cung cấp cách xóa camera có phát sự kiện (đợt này chưa có màn hay API xóa); NV-SA mở Trang chủ, SSE-xem | 1. Xóa Camera Thử 02. | Có `camera.changed`. Card Camera không hoạt động từ 04 thành 03. Camera Thử 02 không còn trong bảng. | AC5 |
| TC-2.2-30 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, DevTools tab Network | 1. Xem response API thống kê. | Số camera Hoạt động là 18, Không hoạt động là 4. Ba camera Bảo trì không nằm trong hai số này. | AC6 |
| TC-2.2-31 | Web | Bộ camera chuẩn; NV-SA mở Trang chủ, DevTools tab Network | 1. Bấm ">" sang trang 2.<br>2. Xem request và response API danh sách camera. | Request mang tham số phân trang offset (bỏ qua 10, lấy 10). Response có 10 camera của trang 2, mỗi camera kèm trạng thái hiển thị. | AC6 |

## 6. Story 2.3: Ba card thống kê trên Trang chủ

| AC | Nội dung |
|---|---|
| AC1 | Endpoint thống kê của `dashboard` trả ba số; không đếm tài khoản phụ, không đếm camera Bảo trì; lấy số qua service của `identity`, `camera` |
| AC2 | Thiếu mã quyền thì API không trả số và Web ẩn card tương ứng; tài khoản chưa có vai trò không thấy card nào |
| AC3 | Bố cục ba card; số luôn hai chữ số (0 hiện "00", 5 hiện "05"); card Camera không hoạt động nền `bg-accent-strong`, hai card còn lại dùng token mới theo Figma 398:10672; tooltip; liên kết "Xem tất cả"; skeleton |
| AC4 | Nhận `camera.changed` hoặc `customer-account.changed` thì số trên card đổi không cần tải lại trang; có test e2e |
| AC5 | Dữ liệu test là camera và tài khoản giả lập |

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-2.3-01 | Web | Dữ liệu chuẩn; NV-SA đăng nhập | 1. Mở Trang chủ. | Card Tài khoản khách hàng: 03. Card Camera hoạt động: 18. Card Camera không hoạt động: 04. | AC1 |
| TC-2.3-02 | Web | Dữ liệu chuẩn; NV-SA đăng nhập | 1. Dev thêm Khách Thử 07, tài khoản phụ Hoạt động, liên kết Khách Thử 02.<br>2. Tải lại Trang chủ.<br>3. Dev thêm Khách Thử 08, tài khoản chính Hoạt động.<br>4. Tải lại Trang chủ. | Bước 2: card Tài khoản khách hàng vẫn 03. Bước 4: card thành 04. | AC1 |
| TC-2.3-03 | Web | Dữ liệu chuẩn; NV-SA đăng nhập | 1. Dev đổi chế độ Camera Thử 01 sang bảo trì và Camera Thử 02 sang bảo trì trong DB.<br>2. Tải lại Trang chủ. | Camera hoạt động: 17. Camera không hoạt động: 03. Tổng hai card là 20, ít hơn 25 camera đúng bằng 5 camera Bảo trì. | AC1 |
| TC-2.3-04 | Web | Dữ liệu chuẩn; token của NV-SA | 1. HTTP client gọi endpoint thống kê của `dashboard` với token NV-SA. | 200. Response có ba số: 3, 18, 4. | AC1 |
| TC-2.3-05 | Web | Code của story đã merge | 1. Đọc code module `dashboard`. | `dashboard` không có bảng, không có migration. Số liệu lấy qua service export của `identity` và `camera`; không truy vấn bảng của module khác. | AC1 |
| TC-2.3-06 | Web | NV-CAM đăng nhập, DevTools tab Network | 1. Mở Trang chủ.<br>2. Xem response API thống kê. | Chỉ có card Camera hoạt động và Camera không hoạt động. Không có card Tài khoản khách hàng. Response không có số tài khoản khách hàng. | AC2 |
| TC-2.3-07 | Web | NV-KH đăng nhập, DevTools tab Network | 1. Mở Trang chủ.<br>2. Xem response API thống kê. | Chỉ có card Tài khoản khách hàng. Không có hai card camera. Response không có hai số camera. | AC2 |
| TC-2.3-08 | Web | NV-0 đăng nhập, DevTools tab Network | 1. Mở Trang chủ.<br>2. Gọi endpoint thống kê bằng HTTP client với token NV-0. | Trang chủ chỉ có lời chào và thông báo "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." Không có card nào. Response không có số nào. | AC2 |
| TC-2.3-09 | Web | Không | 1. HTTP client gọi endpoint thống kê không có token. | 401 dạng Problem Details. | AC2 |
| TC-2.3-10 | Web | NV-TAM mở Trang chủ, thấy hai card camera | 1. Dev gỡ `camera.camera.view` khỏi vai trò NV-TAM trong DB.<br>2. Tải lại trang. | Không còn hai card camera. Response API thống kê không có hai số camera. | AC2 |
| TC-2.3-11 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ, cửa sổ 1440px | 1. So Trang chủ với thiết kế Figma.<br>2. Đo độ rộng ba card bằng DevTools. | Ba card nằm một hàng, rộng bằng nhau. Mỗi card có tiêu đề, số lớn, minh họa. | AC3 |
| TC-2.3-12 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. Đọc số trên ba card. | Tài khoản khách hàng hiện "03". Camera không hoạt động hiện "04". Camera hoạt động hiện "18" (không thêm số 0). | AC3 |
| TC-2.3-13 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. W-OFF(`stream-test-05`).<br>2. Lần lượt W-OFF với `stream-test-06`, `-07`, `-08`, `-10`.<br>3. W-OFF(`stream-test-11`). | Bước 1: card Camera không hoạt động hiện "05". Bước 2: hiện "09". Bước 3: hiện "10". | AC3 |
| TC-2.3-14 | Web | Bộ dữ liệu rỗng (không camera) và không có tài khoản khách hàng chính Hoạt động; NV-SA đăng nhập | 1. Mở Trang chủ. | Cả ba card hiện "00". | AC3 |
| TC-2.3-15 | Web | NV-SA mở Trang chủ | 1. DevTools > Elements: chọn card Camera không hoạt động, xem Computed và Styles của nền.<br>2. Làm như bước 1 với hai card còn lại; so mã màu Computed với Figma 398:10672.<br>3. Đọc code: `packages/design-tokens` và component card. | Bước 1: nền là `bg-accent-strong`, nổi bật hơn hai card còn lại. Bước 2: nền hai card còn lại trùng mã màu trong Figma 398:10672; Styles dùng biến màu. Bước 3: `packages/design-tokens` có token màu mới cho hai nền này; component card không chứa mã hex. | AC3 |
| TC-2.3-16 | Web | NV-SA mở Trang chủ | 1. Rê chuột lên icon (i) của card Tài khoản khách hàng.<br>2. Rời chuột, dùng `Tab` đưa focus tới icon (i).<br>3. Bấm `Esc`. | Bước 1 và 2: tooltip "Tài khoản đang hoạt động". Bước 3: tooltip đóng. | AC3 |
| TC-2.3-17 | Web | NV-SA mở Trang chủ | 1. Rê chuột lên mũi tên của card Tài khoản khách hàng.<br>2. Bấm mũi tên.<br>3. Quay lại Trang chủ, `Tab` tới mũi tên, bấm `Enter`. | Bước 1: tooltip "Xem tất cả". Bước 2 và 3: mở trang "Chức năng đang phát triển". Hai card camera không có mũi tên, không bấm được. | AC3 |
| TC-2.3-18 | Web | NV-SA đăng nhập; DevTools tab Network đặt Slow 3G | 1. Tải lại Trang chủ, quan sát trước khi API thống kê trả về. | Ba card hiện skeleton. Không hiện số tạm như "00" trước khi có dữ liệu. | AC3 |
| TC-2.3-19 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. W-OFF(`stream-test-01`). | Không tải lại trang: Camera hoạt động thành 17, Camera không hoạt động thành 05. | AC4 |
| TC-2.3-20 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. W-ON(`stream-test-02`). | Không tải lại trang: Camera hoạt động thành 19, Camera không hoạt động thành 03. | AC4 |
| TC-2.3-21 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. W-OFF(`stream-test-03`). | Hai card camera giữ nguyên 18 và 04. | AC4, AC1 |
| TC-2.3-22 | Web | Dev cung cấp cách thêm tài khoản khách hàng chính giả lập có phát `customer-account.changed`; NV-SA mở Trang chủ | 1. Thêm Khách Thử 08, tài khoản chính Hoạt động. | Không tải lại trang: card Tài khoản khách hàng từ 03 thành 04. | AC4 |
| TC-2.3-23 | Web | NV-KH mở Trang chủ, DevTools tab Network | 1. W-OFF(`stream-test-01`). | Không có request gọi lại API thống kê. Card Tài khoản khách hàng giữ 03. Hai card camera không xuất hiện. | AC4, AC2 |
| TC-2.3-24 | Web | Code của story đã merge | 1. Xem CI: test e2e của Trang chủ. | Có test e2e: webhook đưa một camera Hoạt động sang ngoại tuyến thì card Camera hoạt động giảm 1, card Camera không hoạt động tăng 1. Test đạt. | AC4 |
| TC-2.3-25 | Web | Code của story đã merge | 1. Đọc seed, fixture, dữ liệu test e2e của Epic 2. | Camera, tài khoản khách hàng, tài khoản nhân viên đều giả lập: email dùng tên miền test, tên dạng "Thử". Không có tên, email, số điện thoại, hình ảnh khách hàng thật. | AC5 |

## 7. Story 2.4: Bảng camera trên Trang chủ

| AC | Nội dung |
|---|---|
| AC1 | Có `camera.camera.view`: khu Danh sách camera dưới ba card, liên kết "Xem tất cả" chuyển tới `_staff/cameras` |
| AC2 | Không có `camera.camera.view` (kể cả chưa có vai trò): không thấy khu; API danh sách trả 403 |
| AC3 | Chỉ cột Tên camera và Trạng thái; không có các cột đã tách; badge có nhãn chữ |
| AC4 | Không hoạt động trước, rồi tên A→Z theo collation tiếng Việt, không phân biệt hoa thường; trùng tên thì theo mã thiết bị; phân trang offset ở `camera` |
| AC5 | Phân trang 10, 20, 50 dòng; mặc định 10; đổi số dòng về trang 1; nút < > tắt ở trang đầu, cuối, có nhãn; hiện số trang hiện tại và tổng số trang |
| AC6 | Skeleton khi đang tải; trạng thái rỗng chép nguyên chữ và hình từ Figma 401:28970, chữ qua `i18n` |
| AC7 | Nhận `camera.changed` thì trang đang xem làm mới, badge đổi không cần tải lại trang; trang đang xem hết dòng thì lùi về trang cuối còn dữ liệu |
| AC8 | Thứ tự `Tab`: card, "Xem tất cả", bảng, phân trang; trạng thái không truyền bằng màu đơn thuần |

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-2.4-01 | Web | Dữ liệu chuẩn; NV-CAM đăng nhập, sau đó lặp lại với NV-SA | 1. Mở Trang chủ.<br>2. Xem khu Danh sách camera. | Khu Danh sách camera nằm dưới hàng card. Tiêu đề khu ở bên trái. Liên kết "Xem tất cả" ở bên phải, màu `text-brand`, gạch chân. | AC1 |
| TC-2.4-02 | Web | NV-CAM mở Trang chủ | 1. Bấm "Xem tất cả".<br>2. Quay lại Trang chủ, `Tab` tới "Xem tất cả", bấm `Enter`. | Cả hai lần chuyển tới màn Danh sách camera, đường dẫn `_staff/cameras`. | AC1 |
| TC-2.4-03 | Web | NV-KH đăng nhập; token của NV-KH | 1. Mở Trang chủ.<br>2. HTTP client gọi API danh sách camera của Trang chủ với token NV-KH. | Bước 1: không có khu Danh sách camera, không có "Xem tất cả". Bước 2: 403 dạng Problem Details. | AC2 |
| TC-2.4-04 | Web | NV-0 đăng nhập; token của NV-0 | 1. Mở Trang chủ.<br>2. HTTP client gọi API danh sách camera với token NV-0. | Bước 1: không có khu Danh sách camera. Bước 2: 403. | AC2 |
| TC-2.4-05 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. Xem tiêu đề cột và dòng của Camera Thử 01. | Chỉ có hai cột: Tên camera, Trạng thái. Ô Tên camera có dòng chính "Camera Thử 01", dòng phụ `stream-test-01`. | AC3 |
| TC-2.4-06 | Web | NV-SA mở Trang chủ | 1. Rê chuột lên tên Camera Thử 01, bấm vào tên.<br>2. Dùng `Tab` đi qua bảng. | Tên camera là chữ thường: không gạch chân, con trỏ không đổi thành bàn tay, bấm không chuyển trang. `Tab` không dừng ở tên camera. | AC3 |
| TC-2.4-07 | Web | NV-SA mở Trang chủ | 1. Xem toàn bộ tiêu đề cột, kể cả khi cuộn ngang bảng. | Không có cột Nôi - Phòng, Thông tin mẹ, Bé được gán, Tài khoản người thân, Tác vụ. Không có cột trống thay thế. | AC3 |
| TC-2.4-08 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ, DevTools tab Network | 1. Xem badge Camera Thử 01, 02, 03.<br>2. So với trạng thái hiển thị trong response API danh sách. | Camera Thử 01: "Hoạt động", màu success. Camera Thử 02: "Không hoạt động", màu error. Camera Thử 03: "Bảo trì", màu warning. Nhãn khớp giá trị trạng thái hiển thị của API. | AC3 |
| TC-2.4-09 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. Đọc thứ tự camera ở trang 1. | Thứ tự: Camera Thử 02, 09, 17, 24, 01, 03, 04, 05, 06, 07. | AC4 |
| TC-2.4-10 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. Bấm ">" sang trang 2.<br>2. Bấm ">" sang trang 3. | Trang 2: Camera Thử 08, 10, 11, 12, 13, 14, 15, 16, 18, 19. Trang 3: Camera Thử 20, 21, 22, 23, 25. | AC4 |
| TC-2.4-11 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ, trang 1 | 1. W-OFF(`stream-test-05`). | Không tải lại trang. Trang 1 thành: Camera Thử 02, 05, 09, 17, 24, 01, 03, 04, 06, 07. | AC4, AC7 |
| TC-2.4-12 | Web | Bộ sắp xếp; NV-SA mở Trang chủ | 1. Chọn 20 dòng.<br>2. Đọc thứ tự 15 camera. | Thứ tự đúng cột STT của bộ sắp xếp: Cổng Chính, Đồi Thông, an khang, Ăng Ten, Ấm Áp, bình minh, Bình Minh, Cầu Thang, Dương Liễu, Đông Hà, Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN. | AC4 |
| TC-2.4-13 | Web | Bộ sắp xếp; NV-SA mở Trang chủ, 20 dòng | 1. So vị trí các cặp: "an khang" với "Ăng Ten"; "yên bình" với "ZEN". | Chữ thường không bị dồn xuống sau chữ hoa: "an khang" đứng đầu nhóm Hoạt động, "yên bình" đứng trước "ZEN". | AC4 |
| TC-2.4-14 | Web | Bộ sắp xếp; NV-SA mở Trang chủ, 20 dòng | 1. So vị trí các cặp: Ăng Ten và Ấm Áp; Dương Liễu và Đông Hà; Em Bé và Êm Đềm; Ốc Đảo và ZEN. | Ă trước Â, D trước Đ, E trước Ê, Ô đứng giữa Ê và Y. Không camera tên có dấu nào bị dồn xuống cuối bảng sau ZEN. | AC4 |
| TC-2.4-15 | Web | Bộ sắp xếp; NV-SA mở Trang chủ, 20 dòng | 1. Xem hai dòng "bình minh" và "Bình Minh". | "bình minh" (`stream-sx-08`) đứng trước "Bình Minh" (`stream-sx-09`): tên trùng khi không phân biệt hoa thường thì xếp theo mã thiết bị. | AC4 |
| TC-2.4-16 | Web | Bộ sắp xếp; NV-SA mở Trang chủ, 20 dòng | 1. W-OFF(`stream-sx-10`) (Ấm Áp).<br>2. W-OFF(`stream-sx-09`) (Bình Minh). | Bước 1: nhóm Không hoạt động thành Ấm Áp, Cổng Chính, Đồi Thông. Bước 2: nhóm Không hoạt động thành Ấm Áp, Bình Minh, Cổng Chính, Đồi Thông; "bình minh" vẫn ở nhóm Hoạt động. | AC4, AC7 |
| TC-2.4-17 | Web | Bộ sắp xếp; NV-SA mở Trang chủ | 1. Để 10 dòng, bấm ">" sang trang 2. | Trang 1 kết thúc ở Đông Hà. Trang 2: Em Bé, Êm Đềm, Ốc Đảo, yên bình, ZEN. Thứ tự liên tục qua ranh giới trang. | AC4, AC5 |
| TC-2.4-18 | Web | Code của story đã merge | 1. Đọc code API danh sách camera của Trang chủ. | Phân trang offset và sắp xếp thực hiện ở module `camera`. `dashboard` không tự ghép, sắp xếp hay phân trang lại danh sách. | AC4 |
| TC-2.4-19 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. Xem bảng và vùng phân trang. | Bảng có 10 dòng. Vùng phân trang nằm giữa, dưới bảng; ô số dòng đang chọn 10; lựa chọn gồm 10, 20, 50. Hiện trang hiện tại 1 và tổng số trang 3. | AC5 |
| TC-2.4-20 | Web | NV-SA mở Trang chủ, trang 1 | 1. Xem nút "<" và ">".<br>2. DevTools > Accessibility: xem tên của hai nút. | "<" bị tắt, ">" bấm được. Tên hai nút lần lượt là "Trang trước", "Trang sau". | AC5 |
| TC-2.4-21 | Web | NV-SA mở Trang chủ | 1. Bấm ">" tới trang 2.<br>2. Bấm ">" tới trang 3. | Bước 1: hiện trang 2 trên tổng 3; cả "<" và ">" bấm được. Bước 2: trang 3 có 5 dòng; hiện trang 3 trên tổng 3; ">" bị tắt, "<" bấm được. | AC5 |
| TC-2.4-22 | Web | NV-SA mở Trang chủ, đang ở trang 2 | 1. Chọn 20 dòng. | Bảng về trang 1, có 20 dòng. Hiện trang 1 trên tổng 2. "<" bị tắt. | AC5 |
| TC-2.4-23 | Web | NV-SA mở Trang chủ, đang ở trang 3 | 1. Chọn 50 dòng. | Bảng về trang 1, có đủ 25 camera. Hiện trang 1 trên tổng 1. Cả "<" và ">" bị tắt. | AC5 |
| TC-2.4-24 | Web | NV-SA mở Trang chủ, trang 1 | 1. `Tab` tới ">", bấm `Enter`.<br>2. `Tab` tới "<", bấm `Space`. | Bước 1: sang trang 2, số trang hiện tại thành 2. Bước 2: về trang 1. | AC5, AC8 |
| TC-2.4-25 | Web | NV-SA đăng nhập; DevTools tab Network đặt Slow 3G | 1. Tải lại Trang chủ, quan sát trước khi API danh sách trả về. | Bảng hiện skeleton cho các hàng. | AC6 |
| TC-2.4-26 | Web | Bộ dữ liệu rỗng; NV-SA đăng nhập | 1. Mở Trang chủ.<br>2. Mở Figma node 401:28970, so từng chữ và hình minh họa với khu Danh sách camera. | Khu Danh sách camera hiện trạng thái rỗng: chữ trùng từng ký tự với Figma 401:28970 (kể cả dấu câu, hoa thường); hình minh họa giống Figma. Không có dòng trống, không có lỗi. Hai card camera hiện "00". | AC6, 2.3 AC3 |
| TC-2.4-27 | Web | Code của story đã merge | 1. Đọc code component trạng thái rỗng và `packages/i18n`. | Chữ trạng thái rỗng lấy từ khóa dịch trong `packages/i18n`, không viết thẳng trong component. | AC6 |
| TC-2.4-28 | Web | Bộ dữ liệu rỗng; NV-SA mở Trang chủ ở tab 1; tab 2 mở màn Thêm camera | 1. Ở tab 2, thêm "Camera Thử 26", mã `stream-test-26`. | Tab 1, không tải lại trang: trạng thái rỗng biến mất, bảng có một dòng Camera Thử 26 với badge "Không hoạt động". | AC6, AC7 |
| TC-2.4-29 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ, trang 1 | 1. W-OFF(`stream-test-01`). | Không tải lại trang. Badge Camera Thử 01 thành "Không hoạt động"; Camera Thử 01 chuyển vào nhóm Không hoạt động ở đầu bảng. | AC7 |
| TC-2.4-30 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ, đang ở trang 2 | 1. W-OFF(`stream-test-10`). | Không tải lại trang. Bảng vẫn ở trang 2, nội dung làm mới: Camera Thử 07, 08, 11, 12, 13, 14, 15, 16, 18, 19. Camera Thử 10 không còn ở trang 2. | AC7 |
| TC-2.4-31 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ, đang chọn 20 dòng | 1. W-ON(`stream-test-02`). | Không tải lại trang. Vẫn 20 dòng mỗi trang. Badge Camera Thử 02 thành "Hoạt động", Camera Thử 02 rời nhóm Không hoạt động. | AC7 |
| TC-2.4-32 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ, DevTools tab Network | 1. W-OFF(`stream-test-12`). | Badge Camera Thử 12 giữ "Bảo trì". Web không gọi lại API danh sách camera. | AC7 |
| TC-2.4-33 | Web | Dữ liệu chuẩn, Dev xóa trước Camera Thử 21, 22, 23, 25 (còn 21 camera); NV-SA mở Trang chủ, 10 dòng, bấm ">" tới trang 3 (chỉ có Camera Thử 20; hiện trang 3 trên tổng 3) | 1. Dev xóa Camera Thử 05 bằng cách xóa có phát sự kiện. | Không tải lại trang. Trang 3 hết dòng nên bảng lùi về trang 2: Camera Thử 10, 11, 12, 13, 14, 15, 16, 18, 19, 20. Hiện trang 2 trên tổng 2; ">" bị tắt. Không hiện trạng thái rỗng. | AC7 |
| TC-2.4-34 | Web | Như TC-2.4-33 nhưng đang ở trang 2 | 1. Dev xóa Camera Thử 05 bằng cách xóa có phát sự kiện. | Bảng vẫn ở trang 2 vì trang 2 còn dòng; nội dung làm mới như TC-2.4-33. Tổng số trang thành 2. | AC7 |
| TC-2.4-35 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ, focus đang ở nút Đăng xuất của Sidebar | 1. Bấm `Tab` liên tục tới hết trang, ghi thứ tự phần tử nhận focus. | Thứ tự: icon (i) và mũi tên của card Tài khoản khách hàng, "Xem tất cả", phần tử trong bảng (nếu có), ô số dòng, "<" (nếu bấm được), ">". Vòng focus luôn thấy ở mọi bước. | AC8 |
| TC-2.4-36 | Web | Dữ liệu chuẩn; NV-SA mở Trang chủ | 1. DevTools > Rendering > Emulate vision deficiencies: chọn Achromatopsia.<br>2. Xem badge của Camera Thử 01, 02, 03. | Ba trạng thái vẫn phân biệt được nhờ nhãn chữ "Hoạt động", "Không hoạt động", "Bảo trì". | AC8 |
