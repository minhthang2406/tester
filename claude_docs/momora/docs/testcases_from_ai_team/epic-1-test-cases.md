# Test case thủ công Epic 1: Đăng nhập Web quản trị

> Nguồn: `_bmad-output/planning-artifacts/epics/epic-1-dang-nhap-web.md` (8 story, 1.1 đến 1.8). Mã FR, NFR, UX-DR tra trong `_bmad-output/planning-artifacts/epics/index.md`.

## 1. Phạm vi

- Đăng nhập Web quản trị bằng Google, chặn tài khoản ngoài tổ chức, bị khóa, đã xóa.
- Phiên làm việc: cấp, làm mới, hết hạn, đăng xuất.
- Sidebar theo quyền, Trang chủ tối thiểu (lời chào, thông báo chưa phân quyền).
- Lệnh CLI tạo Super Admin, khóa, mở khóa, xóa tài khoản nhân viên.
- Header bảo mật Nginx, proxy tin cậy, lint chống chèn HTML.

Ngoài phạm vi: card thống kê, bảng camera, sự kiện SSE `session.revoked` (Epic 2).

Epic này chỉ có Web. Story chỉ có API hoặc CLI (1.1, 1.2, 1.3, 1.7, 1.8) vẫn ghi Nền tảng là Web; cột Tiền điều kiện hoặc Bước thực hiện nêu công cụ dùng.

## 2. Quy ước

### 2.1. Đánh số AC

File epic chưa đánh số AC. File này đánh số như sau:
- AC đánh số theo thứ tự khối **Given** trong từng story: khối Given đầu tiên là AC1, khối kế tiếp là AC2.
- Các dòng **And** nằm ngay sau Then thuộc AC của khối Given đó.
- Khối **And** đứng riêng ở cuối story (không có Given đi trước) tính là AC cuối của story.
- Cột "AC liên quan" ghi số AC của story chứa bảng. Ví dụ AC3 trong bảng Story 1.3 là khối Given thứ ba của Story 1.3.

Dưới tiêu đề mỗi story có danh sách AC tóm tắt để tra nhanh.

### 2.2. Mã test case

`TC-<epic>.<story>-NN`. Ví dụ TC-1.3-01 là test case đầu tiên của Story 1.3.

### 2.3. Câu chữ thông báo

Câu chữ trong cột Kết quả mong đợi chép nguyên văn từ AC. So khớp từng ký tự, kể cả dấu chấm.

## 3. Môi trường và dữ liệu dùng chung

### 3.1. Môi trường

| Mục | Giá trị |
|---|---|
| Hệ thống | Môi trường test dựng bằng `infra/compose/compose.yml` (dịch vụ `api`, `web`, `postgres`, `redis`), truy cập qua proxy TLS bằng HTTPS. Cookie `Secure` và `__Host-` cần HTTPS. |
| Google | Nhà cung cấp OIDC giả lập thay Google. Giả lập cho chọn tài khoản trong danh sách mục 3.3, cho bấm Hủy (trả `error=access_denied`), cho trả lỗi khác (ví dụ `error=server_error`), cho trả ID token sai chữ ký, sai `nonce`, sai `aud`, hết hạn. |
| Tên miền tổ chức | Biến môi trường danh sách tên miền đặt là `momora.test`. |
| Thời hạn cấu hình | Thời hạn khớp email: 7 ngày (mặc định). Access token: đặt ngắn, ví dụ 1 phút. Ân hạn refresh token: ví dụ 30 giây. Thời hạn nghỉ: không đặt (mặc định không giới hạn nghỉ); chỉ test case ghi rõ mới đặt giá trị, ví dụ 5 phút. Ngưỡng giới hạn tần suất: ví dụ 10 request mỗi phút mỗi IP. Ghi lại giá trị thật trong file env test khi chạy. |
| Trình duyệt | Chrome bản mới. DevTools bật "Preserve log" ở tab Network. |
| Công cụ | DevTools (Network, Application > Cookies, Elements, Accessibility, Console). HTTP client: `curl` hoặc Bruno. `psql` vào DB test để kiểm và chuẩn bị dữ liệu. Công cụ giải mã JWT chạy cục bộ. |
| Lệnh CLI | Chạy trong container API: `docker compose -f infra/compose/compose.yml exec api <lệnh>`. Tên lệnh chính xác lấy từ tài liệu triển khai Story 1.1 và 1.7. File này gọi tắt: `cli tao-super-admin`, `cli khoa`, `cli mo-khoa`, `cli xoa`. |

### 3.2. Tài khoản nhân viên chuẩn bị trong DB test

Chỉ dùng email, họ tên giả lập. Không dùng dữ liệu người thật.

| Mã | Email | Họ tên | Trạng thái | Vai trò | `sub` | Cách tạo |
|---|---|---|---|---|---|---|
| TK-SA | `sa@momora.test` | Quản Trị Thử | Hoạt động | Super Admin | `sub-sa` | CLI, sau đó đăng nhập một lần bằng G-SA |
| TK-NV | `nv.a@momora.test` | Nhân Viên A | Hoạt động | Chưa có | `sub-nv-a` | Đăng nhập lần đầu bằng G-NV |
| TK-NV2 | `nv.e@momora.test` | Nhân Viên E | Hoạt động | Chưa có | `sub-nv-e` | Đăng nhập lần đầu bằng G-NV2. Dành cho test khóa, xóa |
| TK-CAM | `nv.cam@momora.test` | Nhân Viên Cam | Hoạt động | Vai trò thử "Xem camera": chỉ có `camera.camera.view` | `sub-nv-cam` | Đăng nhập bằng G-CAM, gán vai trò thử bằng SQL trên DB test |
| TK-NS | `nv.ns@momora.test` | Nhân Viên Ns | Hoạt động | Vai trò thử "Xem nhân viên": chỉ có `identity.staff-account.view` | `sub-nv-ns` | Như TK-CAM |
| TK-KHOA | `nv.khoa@momora.test` | Nhân Viên Khóa | Bị khóa | Chưa có | `sub-nv-khoa` | Đăng nhập bằng G-KHOA, sau đó `cli khoa` |
| TK-XOA | `nv.xoa@momora.test` | Nhân Viên Xóa | Đã xóa | Chưa có | `sub-nv-xoa` | Đăng nhập bằng G-XOA, sau đó `cli xoa` |
| TK-TRUOC-MOI | `nv.moi@momora.test` | (trống) | Hoạt động | Super Admin | Rỗng | `cli tao-super-admin`, không truyền `sub`. Thời điểm tạo: 1 ngày trước |
| TK-TRUOC-CU | `nv.cu@momora.test` | (trống) | Hoạt động | Super Admin | Rỗng | `cli tao-super-admin`, không truyền `sub`. Sửa thời điểm tạo trong DB test về 8 ngày trước |

Vai trò thử "Xem camera", "Xem nhân viên" chỉ có trong DB test. Epic 1 chưa có màn Quản lý vai trò.

Test case làm đổi trạng thái tài khoản (khóa, xóa, gắn `sub`, tự tạo) chạy xong thì đặt lại dữ liệu theo bảng trên.

### 3.3. Tài khoản trên nhà cung cấp OIDC giả lập

| Mã | `email` | `hd` | `email_verified` | `sub` | Ứng với |
|---|---|---|---|---|---|
| G-SA | `sa@momora.test` | `momora.test` | `true` | `sub-sa` | TK-SA |
| G-NV | `nv.a@momora.test` | `momora.test` | `true` | `sub-nv-a` | TK-NV. Họ tên sửa được trên giả lập |
| G-NV2 | `nv.e@momora.test` | `momora.test` | `true` | `sub-nv-e` | TK-NV2 |
| G-CAM | `nv.cam@momora.test` | `momora.test` | `true` | `sub-nv-cam` | TK-CAM |
| G-NS | `nv.ns@momora.test` | `momora.test` | `true` | `sub-nv-ns` | TK-NS |
| G-KHOA | `nv.khoa@momora.test` | `momora.test` | `true` | `sub-nv-khoa` | TK-KHOA |
| G-KHOA-MOI | `nv.khoa@momora.test` | `momora.test` | `true` | `sub-khoa-moi` | TK-KHOA, khớp theo email |
| G-XOA | `nv.xoa@momora.test` | `momora.test` | `true` | `sub-nv-xoa` | TK-XOA, khớp theo `sub` |
| G-XOA-MOI | `nv.xoa@momora.test` | `momora.test` | `true` | `sub-xoa-moi` | TK-XOA, khớp theo email |
| G-MOI | `NV.Moi@momora.test` | `momora.test` | `true` | `sub-moi` | TK-TRUOC-MOI (email khác chữ hoa thường) |
| G-CU | `nv.cu@momora.test` | `momora.test` | `true` | `sub-cu` | TK-TRUOC-CU |
| G-B | `nv.b@momora.test` | `momora.test` | `true` | `sub-nv-b` | Chưa có tài khoản |
| G-C | `nv.c@momora.test` | `momora.test` | `true` | `sub-nv-c` | Chưa có tài khoản. Dùng cho đăng nhập đồng thời |
| G-NGOAI | `ngoai@gmail.test` | Thiếu | `true` | `sub-ngoai` | Ngoài tổ chức |
| G-HD-SAI | `nv.z@momora.test` | `khac.test` | `true` | `sub-hd-sai` | Email có đuôi tổ chức nhưng `hd` sai |
| G-CHUA-XM | `nv.d@momora.test` | `momora.test` | `false` | `sub-chua-xm` | Email chưa xác minh |
| G-NGOAI-TRUNG | `nv.a@momora.test` | Thiếu | `true` | `sub-ngoai-trung` | Ngoài tổ chức, email trùng TK-NV |
| G-TRUNG-EMAIL | `nv.a@momora.test` | `momora.test` | `true` | `sub-khac` | Đúng tổ chức, email trùng TK-NV, khác `sub` |

### 3.4. Thao tác dùng lại

- "Đăng nhập bằng G-X": mở `/sign-in`, bấm "Đăng nhập với Google", chọn G-X trên màn giả lập.
- "Lấy access token": đăng nhập trên Web, mở DevTools > Network, chọn request `POST /api/auth/refresh` hoặc request API bất kỳ, chép giá trị header `Authorization`.
- "Lấy refresh cookie": DevTools > Application > Cookies, chép giá trị cookie bắt đầu bằng `__Host-`.
- "Kiểm audit": truy vấn bảng nhật ký audit trong DB test, sắp theo thời điểm giảm dần.

---

## Story 1.1: Vận hành tạo Super Admin đầu tiên bằng CLI

AC1 migration bảng tài khoản, vai trò, enum trạng thái · AC2 hàm chuẩn hóa email · AC3 CLI tạo tài khoản mới · AC4 CLI với email đã có · AC5 Super Admin có mọi mã quyền, không sửa xóa được · AC6 không có endpoint HTTP tạo Super Admin, danh mục audit trong `contracts`.

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-1.1-01 | Web | DB test trống, chưa chạy migration của story. Công cụ: `psql`. | 1. Chạy migration.<br>2. Xem cấu trúc bảng tài khoản nhân viên trong schema module `identity`. | Bảng có cột: id, `sub`, email, họ tên, trạng thái, thời điểm tạo. `sub` cho phép rỗng. Không có cột đánh dấu xóa riêng. | AC1 |
| TC-1.1-02 | Web | Đã chạy migration. Công cụ: `psql`. | 1. Chèn hai tài khoản cùng `sub` = `sub-trung`.<br>2. Chèn hai tài khoản đều để `sub` rỗng, email khác nhau. | Bước 1: lần chèn thứ hai bị từ chối do trùng `sub`. Bước 2: cả hai dòng chèn được. | AC1 |
| TC-1.1-03 | Web | Có TK-XOA (Đã xóa, email `nv.xoa@momora.test`). Công cụ: `psql`. | Chèn tài khoản mới email `nv.xoa@momora.test`, trạng thái Hoạt động. | Bị từ chối do trùng email. Email duy nhất cả trên dòng Đã xóa. | AC1 |
| TC-1.1-04 | Web | Đã chạy migration. Công cụ: `psql`, mã nguồn `packages/contracts`. | 1. Xem bảng vai trò và bảng gán vai trò.<br>2. Xem dòng vai trò Super Admin.<br>3. Xem enum trạng thái tài khoản trong `contracts`. | Có bảng vai trò, bảng gán vai trò. Super Admin có sẵn, đánh dấu là vai trò hệ thống. Enum trạng thái có đúng 3 giá trị: Hoạt động, Bị khóa, Đã xóa. | AC1 |
| TC-1.1-05 | Web | Chưa có tài khoản `sa.moi@momora.test`. Công cụ: CLI trong container API, `psql`. | 1. Chạy `cli tao-super-admin` với email `"  SA.Moi@Momora.Test  "` (có khoảng trắng đầu cuối, chữ hoa).<br>2. Xem email đã lưu.<br>3. Chạy lại với email `sa.moi@momora.test`. | Bước 2: email lưu là `sa.moi@momora.test`. Bước 3: lệnh báo đã tồn tại, không tạo dòng mới. Số tài khoản có email này là 1. | AC2, AC4 |
| TC-1.1-06 | Web | Chưa có tài khoản `sa.hai@momora.test`. Công cụ: CLI, `psql`. | 1. Chạy `cli tao-super-admin` với email `sa.hai@momora.test`, không truyền `sub`.<br>2. Đọc đầu ra lệnh.<br>3. Xem tài khoản và vai trò trong DB.<br>4. Kiểm audit. | Lệnh kết thúc exit code 0, in id tài khoản. Đầu ra không có khóa, token, mật khẩu, chuỗi bí mật. Tài khoản trạng thái Hoạt động, có vai trò Super Admin, `sub` rỗng. Audit có một dòng: hành động cấp Super Admin, người thực hiện `system`, đối tượng là id vừa in. | AC3 |
| TC-1.1-07 | Web | Chưa có tài khoản `sa.ba@momora.test`. Công cụ: CLI, `psql`. | Chạy `cli tao-super-admin` với email `sa.ba@momora.test` và `sub` = `sub-sa-ba`. | Tài khoản tạo với `sub` = `sub-sa-ba`, Hoạt động, có Super Admin. | AC3 |
| TC-1.1-08 | Web | Có TK-NV (Hoạt động, chưa có vai trò). Công cụ: CLI, `psql`. | 1. Đếm số tài khoản.<br>2. Chạy `cli tao-super-admin` với email `nv.a@momora.test`.<br>3. Đếm lại, xem vai trò TK-NV, kiểm audit. | Số tài khoản không đổi. TK-NV có thêm vai trò Super Admin. Audit có dòng cấp Super Admin cho TK-NV, người thực hiện `system`. | AC4 |
| TC-1.1-09 | Web | Có TK-SA. Ghi lại số dòng audit. Công cụ: CLI, `psql`. | 1. Chạy `cli tao-super-admin` với email `sa@momora.test`.<br>2. Xem exit code (`echo $?`).<br>3. Đếm tài khoản, dòng gán vai trò, dòng audit. | Lệnh báo đã tồn tại, exit code 0. Không tạo dòng tài khoản mới, không thêm dòng gán vai trò, không thêm dòng audit. | AC4 |
| TC-1.1-10 | Web | Có TK-KHOA (Bị khóa). Công cụ: CLI, `psql`. | 1. Chạy `cli tao-super-admin` với email `nv.khoa@momora.test`.<br>2. Xem exit code (`echo $?`).<br>3. Xem vai trò TK-KHOA. | Lệnh từ chối, exit code khác 0. TK-KHOA không có vai trò Super Admin. | AC4 |
| TC-1.1-11 | Web | Có TK-XOA (Đã xóa). Công cụ: CLI, `psql`. | 1. Chạy `cli tao-super-admin` với email `nv.xoa@momora.test`.<br>2. Xem exit code. | Lệnh từ chối, exit code khác 0. Không tạo tài khoản mới. TK-XOA vẫn Đã xóa. | AC4 |
| TC-1.1-12 | Web | TK-SA đã đăng nhập. Công cụ: HTTP client, mã nguồn `packages/contracts`. | 1. Gọi `GET /api/me` bằng access token của TK-SA.<br>2. So danh sách mã quyền với danh mục mã quyền khai báo trong `contracts`. | Danh sách mã quyền của TK-SA bằng đúng toàn bộ danh mục trong `contracts`. | AC5 |
| TC-1.1-13 | Web | Nhánh thử có thêm một mã quyền mới `thu.tai-nguyen.view` vào `contracts`, không thêm migration. Dev hỗ trợ build lại API. Công cụ: HTTP client. | 1. Triển khai nhánh thử lên môi trường test.<br>2. Gọi `GET /api/me` bằng access token của TK-SA. | Danh sách mã quyền có `thu.tai-nguyen.view`. Không cần chạy migration. | AC5 |
| TC-1.1-14 | Web | API đang chạy. Công cụ: tài liệu OpenAPI sinh từ API, HTTP client. | 1. Mở tài liệu OpenAPI, tìm mọi endpoint sửa hoặc xóa vai trò.<br>2. Nếu có endpoint vai trò, gọi sửa và xóa với id vai trò Super Admin bằng token TK-SA. | Không có endpoint nào sửa hoặc xóa được vai trò Super Admin. Vai trò Super Admin trong DB không đổi. | AC5 |
| TC-1.1-15 | Web | API đang chạy. Công cụ: tài liệu OpenAPI, mã nguồn `packages/contracts`, `psql`. | 1. Tìm trong OpenAPI endpoint tạo Super Admin hoặc gán vai trò Super Admin.<br>2. Mở danh mục hành động audit trong `contracts`.<br>3. So giá trị hành động của dòng audit ở TC-1.1-06 với danh mục. | Không có endpoint HTTP tạo Super Admin. Danh mục hành động audit có trong `contracts`. Hành động cấp Super Admin thuộc danh mục. | AC6 |

## Story 1.2: API chỉ cho nhân viên có phiên hợp lệ truy cập

AC1 migration bảng phiên · AC2 access token mang id phiên, khác khóa vùng khách · AC3 mọi handler khai báo vùng · AC4 guard tra DB mỗi request · AC5 `GET /api/me`.

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-1.2-01 | Web | DB test chưa có bảng phiên nhân viên. Công cụ: `psql`. | 1. Chạy migration.<br>2. Xem cấu trúc bảng phiên nhân viên. | Bảng có cột: id, tài khoản, thời điểm tạo, thời điểm hết hạn tuyệt đối, thời điểm thu hồi. | AC1 |
| TC-1.2-02 | Web | TK-NV đăng nhập trên Web. Công cụ: DevTools, công cụ giải mã JWT cục bộ, `psql`. | 1. Lấy access token.<br>2. Giải mã phần payload.<br>3. So id phiên với bảng phiên. | Payload có id tài khoản TK-NV, id phiên có trong bảng phiên, `audience` vùng nhân viên. | AC2 |
| TC-1.2-03 | Web | Có token vùng khách lấy từ luồng đăng nhập khách hiện có trên môi trường test. Công cụ: HTTP client. | Gọi `GET /api/me` với header `Authorization` mang token khách. | Nhận 401. | AC2 |
| TC-1.2-04 | Web | Có access token của TK-SA. Công cụ: HTTP client. | Gọi một route vùng khách (ví dụ route của module `viewing`) bằng token nhân viên. | Nhận 401. | AC2 |
| TC-1.2-05 | Web | API đang chạy. Công cụ: HTTP client, tài liệu OpenAPI. | 1. Gọi route health, không token.<br>2. Gọi từng route của `viewing`, `camera`, không token.<br>3. Gọi lại các route ở bước 2 với token đúng vùng. | Bước 1: health trả kết quả bình thường (vùng công khai). Bước 2: các route không công khai nhận 401. Bước 3: route nhận token đúng vùng, không trả 401. | AC3 |
| TC-1.2-06 | Web | Nhánh thử có thêm một handler không khai báo vùng. Dev hỗ trợ build. Công cụ: CI, HTTP client. | 1. Chạy bộ test e2e trên nhánh thử.<br>2. Triển khai nhánh thử, gọi handler đó có và không có token TK-SA. | Bước 1: test e2e duyệt route thất bại, chỉ ra route không khai báo vùng. Bước 2: request bị từ chối trong cả hai trường hợp. | AC3 |
| TC-1.2-07 | Web | TK-SA đăng nhập. Công cụ: HTTP client. | Gọi một route vùng nhân viên yêu cầu mã quyền (ví dụ route camera) bằng access token TK-SA. | Nhận kết quả thành công, không 401, không 403. | AC4 |
| TC-1.2-08 | Web | TK-NV đăng nhập, đã lấy access token còn hạn. Công cụ: HTTP client, `psql`. | 1. Đặt thời điểm thu hồi cho phiên của token trong DB test.<br>2. Gọi `GET /api/me` bằng access token đó (vẫn còn hạn). | Nhận 401. | AC4 |
| TC-1.2-09 | Web | TK-NV đăng nhập, access token còn hạn. Công cụ: HTTP client, `psql`. | 1. Đặt thời điểm hết hạn tuyệt đối của phiên về quá khứ.<br>2. Gọi `GET /api/me`. | Nhận 401. | AC4 |
| TC-1.2-10 | Web | TK-NV2 đăng nhập, access token còn hạn. Công cụ: HTTP client, `psql`. | 1. Gọi `GET /api/me`, xác nhận 200.<br>2. Đổi trạng thái TK-NV2 thành Bị khóa trong DB test.<br>3. Gọi lại ngay bằng cùng token.<br>4. Đặt lại Hoạt động, đổi sang Đã xóa, gọi lại. | Bước 3 và bước 4 đều nhận 401 ngay request kế tiếp, không cần chờ. | AC4 |
| TC-1.2-11 | Web | TK-NV đăng nhập (chưa có vai trò). Công cụ: HTTP client. | Gọi route camera yêu cầu `camera.camera.view` bằng access token TK-NV. | Nhận 403. | AC4 |
| TC-1.2-12 | Web | TK-NV đăng nhập, access token còn hạn. Công cụ: HTTP client, `psql`. | 1. Gọi route camera, xác nhận 403.<br>2. Gán vai trò thử "Xem camera" cho TK-NV trong DB.<br>3. Gọi lại bằng cùng token.<br>4. Gỡ vai trò, gọi lại. | Bước 3: thành công. Bước 4: 403. Thay đổi có hiệu lực ngay request kế tiếp. | AC4 |
| TC-1.2-13 | Web | TK-SA đăng nhập. Công cụ: HTTP client, mã nguồn `packages/contracts`. | Gọi `GET /api/me`. | Nhận 200. Body có id, họ tên, email, trạng thái, danh sách vai trò, danh sách mã quyền; đúng schema trong `contracts`. | AC5 |
| TC-1.2-14 | Web | TK-NV đăng nhập. Công cụ: HTTP client. | Gọi `GET /api/me`. | Danh sách vai trò rỗng, danh sách mã quyền rỗng. | AC5 |
| TC-1.2-15 | Web | Công cụ: HTTP client. | 1. Gọi `GET /api/me` không có header `Authorization`.<br>2. Gọi với access token đã quá hạn (chờ quá thời hạn access token).<br>3. Gọi với access token bị sửa một ký tự ở phần chữ ký. | Cả ba nhận 401, `Content-Type: application/problem+json`, body theo Problem Details có `code` dạng `<MODULE>_<LY_DO>`. | AC5 |

## Story 1.3: Nhân viên đăng nhập bằng Google và nhận phiên làm việc

AC1 `start`, cookie giao dịch, lọc `returnTo` · AC2 thứ tự kiểm · AC3 ngoài tổ chức · AC4 thứ tự tra tài khoản · AC5 `sub` đã gắn · AC6 tài khoản tạo trước trong hạn · AC7 tự tạo tài khoản, callback đồng thời · AC8 xung đột email · AC9 bị khóa · AC10 đã xóa · AC11 người dùng hủy · AC12 lỗi chung · AC13 kết thúc đăng nhập, phiên độc lập mỗi trình duyệt · AC14 audit mọi kết quả · AC15 `POST /api/auth/refresh` · AC16 e2e dùng OIDC giả lập, tài liệu triển khai.

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-1.3-01 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | 1. Mở `/api/auth/google/start?returnTo=/cameras`.<br>2. Xem phản hồi chuyển hướng và URL đích. | API chuyển hướng tới màn ủy quyền của OIDC giả lập. URL đích có `response_type=code`, `code_challenge`, `code_challenge_method=S256`, `state`, `nonce`, `prompt=select_account`. | AC1 |
| TC-1.3-02 | Web | Như TC-1.3-01. Công cụ: DevTools Network, Console. | 1. Xem header `Set-Cookie` của phản hồi `start`.<br>2. Gõ `document.cookie` trong Console. | Có cookie giao dịch với `HttpOnly`, `Secure`, `SameSite=Lax`, thời gian sống ngắn (`Max-Age` hoặc `Expires` tính bằng phút). `document.cookie` không chứa cookie này. | AC1 |
| TC-1.3-03 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | 1. Mở `/api/auth/google/start?returnTo=https://evil.test/x`.<br>2. Chọn G-SA.<br>3. Xem header `Location` của phản hồi callback. | Sau đăng nhập về `/` trên Web Momora. Không chuyển tới `evil.test`. | AC1 |
| TC-1.3-04 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | Lặp TC-1.3-03 với `returnTo=//evil.test`. | Về `/`. | AC1 |
| TC-1.3-05 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | Lặp TC-1.3-03 với `returnTo=%2F%5Cevil.test` (giải mã là `/\evil.test`). | Về `/`. | AC1 |
| TC-1.3-06 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | Lặp TC-1.3-03 lần lượt với: `returnTo=javascript:alert(1)`, `returnTo=` (rỗng), không có tham số `returnTo`, `returnTo=%2F%2Fevil.test`. | Cả bốn trường hợp về `/`. Không chạy script, không rời Web Momora. | AC1 |
| TC-1.3-07 | Web | Chưa đăng nhập. | 1. Mở `/api/auth/google/start?returnTo=%2Fcameras%3Fpage%3D2`.<br>2. Chọn G-SA. | Về đúng `/cameras?page=2`. | AC1, AC13 |
| TC-1.3-08 | Web | Có TK-NV. Ghi lại họ tên, email, `sub`, số phiên của TK-NV. Công cụ: `psql`. | 1. Đăng nhập bằng G-NGOAI-TRUNG (email trùng TK-NV, `hd` thiếu).<br>2. Xem URL màn Đăng nhập.<br>3. Kiểm DB và audit. | Về màn Đăng nhập kèm mã lỗi ngoài tổ chức, không phải mã xung đột email. TK-NV không đổi họ tên, email, `sub`. Không thêm phiên. Audit ghi mã lý do ngoài tổ chức. | AC2, AC3 |
| TC-1.3-09 | Web | Chưa đăng nhập. Công cụ: trình duyệt, `psql`. | 1. Mở `/api/auth/google/start`, sửa URL ủy quyền thêm `hd=momora.test` trước khi tới giả lập.<br>2. Chọn G-NGOAI. | Về màn Đăng nhập kèm mã lỗi ngoài tổ chức. Tham số `hd` của request không được tin. Không tạo tài khoản. | AC2, AC3 |
| TC-1.3-10 | Web | Có G-HD-SAI (email đuôi `@momora.test`, `hd` = `khac.test`). Công cụ: `psql`. | Đăng nhập bằng G-HD-SAI. | Về màn Đăng nhập kèm mã lỗi ngoài tổ chức. Đuôi email không được dùng làm bằng chứng tổ chức. Không có tài khoản `nv.z@momora.test`. | AC2, AC3 |
| TC-1.3-11 | Web | Giả lập đặt trả ID token sai chữ ký cho G-NGOAI. | Đăng nhập bằng G-NGOAI. | Về màn Đăng nhập kèm mã lỗi chung, không phải mã ngoài tổ chức. ID token được kiểm trước `hd`. | AC2, AC12 |
| TC-1.3-12 | Web | Ghi lại số tài khoản nhân viên. Công cụ: `psql`. | Đăng nhập bằng G-NGOAI (`hd` thiếu). | Về màn Đăng nhập kèm mã lỗi ngoài tổ chức. Số tài khoản không đổi. Không có phiên mới. | AC3 |
| TC-1.3-13 | Web | Ghi lại số tài khoản nhân viên. Công cụ: `psql`. | Đăng nhập bằng G-CHUA-XM (`hd` đúng, `email_verified = false`). | Về màn Đăng nhập kèm mã lỗi ngoài tổ chức. Số tài khoản không đổi. | AC3 |
| TC-1.3-14 | Web | Có TK-NV. Sửa họ tên của G-NV trên giả lập thành "Nhân Viên A Mới". Công cụ: `psql`. | 1. Đăng nhập bằng G-NV.<br>2. Xem TK-NV trong DB và bảng phiên. | TK-NV có họ tên "Nhân Viên A Mới". Có phiên mới cho TK-NV. Vào Web thành công. | AC5 |
| TC-1.3-15 | Web | Có TK-NV2. Sửa email của G-NV2 trên giả lập thành `nv.e2@momora.test`, giữ `sub-nv-e`. Công cụ: `psql`. | Đăng nhập bằng G-NV2. | TK-NV2 có email `nv.e2@momora.test`. Không tạo tài khoản mới. Đăng nhập thành công. | AC5 |
| TC-1.3-16 | Web | Có TK-TRUOC-MOI (tạo 1 ngày trước, `sub` rỗng, có Super Admin). Công cụ: `psql`. | 1. Đăng nhập bằng G-MOI (email `NV.Moi@momora.test`).<br>2. Xem TK-TRUOC-MOI và audit. | TK-TRUOC-MOI được gắn `sub` = `sub-moi`, giữ vai trò Super Admin. Audit có dòng gắn `sub`. Không tạo tài khoản mới. Vào Web thành công. | AC6 |
| TC-1.3-17 | Web | Chưa có tài khoản `nv.b@momora.test`. Công cụ: `psql`. | 1. Đăng nhập bằng G-B.<br>2. Xem tài khoản mới trong DB. | Có đúng một tài khoản: email `nv.b@momora.test`, họ tên lấy từ G-B, `sub` = `sub-nv-b`, trạng thái Hoạt động, không có vai trò. Vào Trang chủ. | AC7 |
| TC-1.3-18 | Web | Chưa có tài khoản `nv.c@momora.test`. Hai trình duyệt khác nhau (hoặc hai cửa sổ ẩn danh). Công cụ: `psql`. | 1. Ở cả hai trình duyệt, mở `/sign-in`, bấm "Đăng nhập với Google", dừng ở màn chọn tài khoản giả lập.<br>2. Chọn G-C ở hai trình duyệt gần như cùng lúc.<br>3. Đếm tài khoản có `sub` = `sub-nv-c`, đếm phiên của tài khoản đó. | Chỉ có một tài khoản với `sub-nv-c`. Cả hai trình duyệt đăng nhập thành công, vào Trang chủ. Tài khoản có hai phiên, mỗi trình duyệt một phiên. | AC7 |
| TC-1.3-19 | Web | Có TK-NV (Hoạt động, `sub-nv-a`). Công cụ: `psql`. | 1. Đăng nhập bằng G-TRUNG-EMAIL (email `nv.a@momora.test`, `sub-khac`).<br>2. Xem URL màn Đăng nhập, TK-NV, audit. | Về màn Đăng nhập kèm mã `IDENTITY_EMAIL_CONFLICT`. `sub` của TK-NV vẫn là `sub-nv-a`. Không tạo phiên. Audit có dòng xung đột email, đối tượng là TK-NV. | AC4, AC8 |
| TC-1.3-20 | Web | Có TK-TRUOC-CU (Hoạt động, tạo 8 ngày trước, `sub` rỗng). Công cụ: `psql`. | Đăng nhập bằng G-CU. | Về màn Đăng nhập kèm mã `IDENTITY_EMAIL_CONFLICT`. `sub` của TK-TRUOC-CU vẫn rỗng. Audit có dòng xung đột email, đối tượng là TK-TRUOC-CU. Không tạo tài khoản mới. | AC8 |
| TC-1.3-21 | Web | Có TK-KHOA. Công cụ: DevTools Network, `psql`. | 1. Đăng nhập bằng G-KHOA.<br>2. Xem `Set-Cookie` của phản hồi callback, bảng phiên. | Về màn Đăng nhập kèm mã lỗi bị khóa. Không có refresh cookie mới. Không thêm phiên cho TK-KHOA. | AC9 |
| TC-1.3-22 | Web | Có TK-XOA. Công cụ: `psql`. | Đăng nhập bằng G-XOA (khớp theo `sub`). | Về màn Đăng nhập kèm mã lỗi đã xóa. Không tạo phiên. Không tạo tài khoản mới. | AC10 |
| TC-1.3-23 | Web | Có TK-XOA. Ghi lại số tài khoản. Công cụ: `psql`. | Đăng nhập bằng G-XOA-MOI (email `nv.xoa@momora.test`, `sub` mới). | Về màn Đăng nhập kèm mã lỗi đã xóa, không phải `IDENTITY_EMAIL_CONFLICT`. Số tài khoản không đổi. TK-XOA vẫn Đã xóa, `sub` không đổi. | AC4, AC10 |
| TC-1.3-24 | Web | Có TK-KHOA. Công cụ: `psql`. | Đăng nhập bằng G-KHOA-MOI (email `nv.khoa@momora.test`, `sub` mới). | Về màn Đăng nhập kèm mã lỗi bị khóa, không phải `IDENTITY_EMAIL_CONFLICT`. Không tạo phiên. `sub` của TK-KHOA không đổi. | AC4, AC9 |
| TC-1.3-25 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | 1. Mở `/sign-in`, bấm "Đăng nhập với Google".<br>2. Bấm Hủy trên màn chọn tài khoản giả lập.<br>3. Xem URL màn Đăng nhập. | Callback nhận `error=access_denied`. Về màn Đăng nhập kèm mã hủy, khác mã lỗi chung. Không tạo phiên. | AC11 |
| TC-1.3-26 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | 1. Bắt đầu đăng nhập, chọn G-SA.<br>2. Trước khi callback chạy, chặn chuyển hướng (DevTools > Network > Block request URL `/api/auth/google/callback*`), chép URL callback.<br>3. Sửa giá trị `state` trong URL, bỏ chặn, mở URL đã sửa. | Về màn Đăng nhập kèm mã lỗi chung. Không tạo phiên. | AC12 |
| TC-1.3-27 | Web | Chưa đăng nhập. Công cụ: DevTools Application. | 1. Bắt đầu đăng nhập, dừng ở màn chọn tài khoản.<br>2. Xóa cookie giao dịch OIDC.<br>3. Chọn G-SA. | Về màn Đăng nhập kèm mã lỗi chung. Không tạo phiên. | AC12 |
| TC-1.3-28 | Web | Chưa đăng nhập. Biết thời gian sống cookie giao dịch. | 1. Bắt đầu đăng nhập, dừng ở màn chọn tài khoản.<br>2. Chờ quá thời gian sống của cookie giao dịch.<br>3. Chọn G-SA. | Về màn Đăng nhập kèm mã lỗi chung. Không tạo phiên. | AC12 |
| TC-1.3-29 | Web | Giả lập đặt trả `error=server_error`. | Bắt đầu đăng nhập, chọn G-SA. | Về màn Đăng nhập kèm mã lỗi chung, khác mã hủy. Không tạo phiên. | AC12 |
| TC-1.3-30 | Web | Giả lập cho chọn kiểu ID token lỗi. | Đăng nhập bằng G-SA bốn lần, mỗi lần giả lập trả một kiểu ID token lỗi: sai chữ ký, `nonce` khác, `aud` khác, đã hết hạn. | Cả bốn lần về màn Đăng nhập kèm mã lỗi chung. Không tạo phiên. | AC12 |
| TC-1.3-31 | Web | Công cụ: DevTools Network. | 1. Đăng nhập bằng G-SA thành công, chép URL callback (có `code`, `state`).<br>2. Mở lại URL callback đó trong cùng trình duyệt. | Lần mở lại về màn Đăng nhập kèm mã lỗi chung. Không tạo phiên thứ hai. | AC12, AC13 |
| TC-1.3-32 | Web | Chưa đăng nhập. Công cụ: DevTools Network, Application, `psql`. | 1. Đăng nhập bằng G-SA với `returnTo=/`.<br>2. Xem `Set-Cookie` của phản hồi callback.<br>3. Xem bảng phiên. | Có cookie refresh tên bắt đầu `__Host-`, có `HttpOnly`, `Secure`, `SameSite=Strict`, `Path=/`, không có `Domain`. Cookie giao dịch bị xóa. `Location` là `/`. Phiên mới có hạn tuyệt đối bằng thời điểm tạo cộng 24 giờ. | AC13 |
| TC-1.3-33 | Web | Công cụ: DevTools Network (Preserve log), Application, `psql`. | 1. Đăng nhập bằng G-SA.<br>2. Xem URL mọi request trong chuỗi chuyển hướng.<br>3. Xem Local Storage, Session Storage, body phản hồi.<br>4. So giá trị refresh token lưu trong DB với giá trị cookie. | Không URL nào chứa access token, refresh token, ID token hay access token của Google (chỉ có `code`, `state` do giả lập trả). Client không nhận token Google. Giá trị trong DB là hash, khác giá trị cookie. | AC13 |
| TC-1.3-34 | Web | TK-SA đã đăng nhập trên trình duyệt A (có refresh cookie R1). Công cụ: DevTools, HTTP client, `psql`. | 1. Chép R1.<br>2. Trên trình duyệt A, mở `/sign-in`, đăng nhập lại bằng G-SA.<br>3. Xem bảng phiên.<br>4. Chờ hết ân hạn, gọi `POST /api/auth/refresh` bằng R1 với `Origin` đúng. | Phiên cũ có thời điểm thu hồi. Có phiên mới. Bước 4 nhận 401. | AC13 |
| TC-1.3-35 | Web | TK-SA đăng nhập trên trình duyệt A, đang ở Trang chủ. Trình duyệt B chưa đăng nhập. Công cụ: `psql`. | 1. Ở trình duyệt B, đăng nhập bằng G-SA.<br>2. Xem bảng phiên.<br>3. Ở trình duyệt A, chờ quá thời hạn access token, bấm một liên kết. | Có hai phiên còn hiệu lực cho TK-SA. Phiên của trình duyệt A không bị thu hồi. Trình duyệt A vẫn làm việc bình thường, không về màn Đăng nhập. | AC13 |
| TC-1.3-36 | Web | Công cụ: `psql`. | Lần lượt tạo các kết quả: đăng nhập thành công (G-SA), ngoài tổ chức (G-NGOAI), bị khóa (G-KHOA), đã xóa (G-XOA), xung đột email (G-TRUNG-EMAIL), hủy, lỗi chung (sửa `state`). Sau mỗi lần, kiểm audit. | Mỗi lần có đúng một dòng audit: hành động đăng nhập, kết quả, mã lý do, `requestId`, IP. Đối tượng là id tài khoản khớp được (TK-SA, TK-KHOA, TK-XOA); với xung đột email là TK-NV (tài khoản trùng email); với ngoài tổ chức, hủy, lỗi chung là id giao dịch đăng nhập. | AC14 |
| TC-1.3-37 | Web | Đã chạy TC-1.3-36. Công cụ: mã nguồn `packages/contracts`, `psql`. | So mọi mã lý do từ chối trong audit với danh mục mã lỗi trong `contracts`. | Mọi mã lý do từ chối đều có trong `contracts`. | AC14 |
| TC-1.3-38 | Web | TK-SA đăng nhập. Công cụ: HTTP client. | 1. Gọi `POST /api/auth/refresh` với refresh cookie R1 và `Origin` đúng origin cấu hình.<br>2. Xem body, `Set-Cookie`. | Nhận 200. Body có access token mới. `Set-Cookie` đặt refresh cookie mới R2, khác R1. | AC15 |
| TC-1.3-39 | Web | Đã có R1, R2 từ TC-1.3-38. Công cụ: HTTP client. | Chờ hết ân hạn, gọi refresh bằng R1. | Nhận 401. R1 hết hiệu lực. | AC15 |
| TC-1.3-40 | Web | TK-NV2 đăng nhập, có refresh cookie. Công cụ: HTTP client, `psql`. | 1. Đổi TK-NV2 thành Bị khóa trong DB test.<br>2. Gọi refresh với `Origin` đúng. | Nhận 401. `Set-Cookie` xóa refresh cookie. Không có access token trong body. | AC15 |
| TC-1.3-41 | Web | TK-NV đăng nhập, có refresh cookie. Công cụ: HTTP client, `psql`. | 1. Đặt thời điểm thu hồi cho phiên trong DB test.<br>2. Gọi refresh với `Origin` đúng. | Nhận 401. `Set-Cookie` xóa refresh cookie. | AC15 |
| TC-1.3-42 | Web | Công cụ: HTTP client. | Gọi `POST /api/auth/refresh` với `Origin` đúng nhưng không gửi cookie. | Nhận 401 Problem Details. Không có access token. | AC15 |
| TC-1.3-43 | Web | Có refresh cookie hợp lệ. Công cụ: HTTP client. | Gọi refresh với `Origin` đúng, cookie bị sửa một ký tự. | Nhận 401 Problem Details. Không có access token. | AC15 |
| TC-1.3-44 | Web | Có refresh cookie hợp lệ. Công cụ: HTTP client, `psql`. | 1. Gọi refresh với cookie hợp lệ, `Origin: https://evil.test`.<br>2. Gọi lại với cookie hợp lệ, không có header `Origin`.<br>3. Gọi lại với cookie đó, `Origin` đúng. | Bước 1, 2: nhận 403 Problem Details. Không có access token, không có `Set-Cookie` cấp cookie mới. Bước 3: nhận 200, phiên không bị ảnh hưởng. | AC15 |
| TC-1.3-45 | Web | Công cụ: cấu hình CI, file env test, log mạng của runner. | 1. Xem biến issuer OIDC dùng trong job e2e.<br>2. Chạy bộ e2e, xem log mạng hoặc log API. | Issuer trỏ tới nhà cung cấp OIDC giả lập. Không có request tới `accounts.google.com` hay `oauth2.googleapis.com`. | AC16 |
| TC-1.3-46 | Web | Công cụ: tài liệu triển khai của story. | Đọc phần cấu hình OAuth client. | Có ghi consent screen chế độ Internal và `redirect_uri` cho từng môi trường. | AC16 |

## Story 1.4: Nhân viên dùng màn Đăng nhập và vào Trang chủ tối thiểu

AC1 giao diện màn Đăng nhập · AC2 bấm "Đăng nhập với Google" · AC3 thông báo lỗi theo mã · AC4 chưa đăng nhập mở vùng nhân viên · AC5 `ensureSession()` và nguồn dữ liệu quyền · AC6 đăng nhập thành công về `returnTo` · AC7 tài khoản chưa có vai trò · AC8 tài khoản có vai trò · AC9 cửa sổ dưới 1440px · AC10 bàn phím, i18n.

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-1.4-01 | Web | Chưa đăng nhập. Cửa sổ 1440px. | Mở `/sign-in`. | Nửa trái: ảnh minh họa và khẩu hiệu. Nửa phải: logo, tiêu đề "Momora", lời chào "Chào mừng bạn quay lại!", nút "Đăng nhập với Google". Không có thông báo lỗi. | AC1 |
| TC-1.4-02 | Web | Chưa đăng nhập. | Mở `/sign-in`, tìm mọi ô nhập, nút, liên kết đăng nhập. | Không có ô email, mật khẩu, nút đăng nhập khác. Chỉ có nút "Đăng nhập với Google". | AC1 |
| TC-1.4-03 | Web | Chưa đăng nhập. Công cụ: DevTools Elements, Network. | 1. Chọn nút "Đăng nhập với Google", xem Styles của viền, nền, bo góc, bóng.<br>2. Xem request tải logo Google. | Giá trị màu, bo góc, bóng lấy từ biến CSS của token, không có mã màu viết thẳng. Logo Google tải từ origin của Web, không gọi tên miền ngoài. | AC1 |
| TC-1.4-04 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | 1. Mở `/sign-in?returnTo=%2Fcameras`.<br>2. Bấm "Đăng nhập với Google". | Trình duyệt chuyển cả trang tới `/api/auth/google/start?returnTo=%2Fcameras`. | AC2 |
| TC-1.4-05 | Web | Chưa đăng nhập. Công cụ: DevTools Network. | Mở `/sign-in` không có `returnTo`, bấm "Đăng nhập với Google". | Chuyển tới `/api/auth/google/start` với `returnTo=/` (hoặc `%2F`). | AC2 |
| TC-1.4-06 | Web | Chưa đăng nhập. Công cụ: DevTools Network, chế độ "Slow 3G". | 1. Bấm "Đăng nhập với Google".<br>2. Trong lúc chờ, bấm nút thêm 3 lần. | Spinner thay logo Google, nhãn "Đăng nhập với Google" giữ nguyên. Nút không nhận bấm lặp. Network chỉ có một request `start`. | AC2 |
| TC-1.4-07 | Web | Chưa đăng nhập. | 1. Đăng nhập bằng G-NGOAI để màn hiện thông báo ngoài tổ chức.<br>2. Bấm "Đăng nhập với Google". | Thông báo lỗi cũ biến mất ngay khi bấm. | AC2 |
| TC-1.4-08 | Web | Chưa đăng nhập. | 1. Mở `/sign-in?returnTo=https%3A%2F%2Fevil.test`.<br>2. Bấm "Đăng nhập với Google", chọn G-SA. | Sau đăng nhập vào Trang chủ `/` của Web Momora. Không chuyển tới `evil.test`. | AC2, AC6 |
| TC-1.4-09 | Web | Chưa đăng nhập. | Đăng nhập bằng G-NGOAI. | Ở lại màn Đăng nhập. Dưới nút hiện đúng câu "Tài khoản không thuộc tổ chức Momora. Vui lòng đăng nhập bằng email nhân viên Momora." | AC3 |
| TC-1.4-10 | Web | Có TK-KHOA. | Đăng nhập bằng G-KHOA. | Ở lại màn Đăng nhập. Dưới nút hiện đúng câu "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên." | AC3 |
| TC-1.4-11 | Web | Có TK-XOA. | Đăng nhập bằng G-XOA. | Ở lại màn Đăng nhập. Dưới nút hiện đúng câu "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên." | AC3 |
| TC-1.4-12 | Web | Chưa đăng nhập. Công cụ: DevTools Elements, Accessibility. | 1. Đăng nhập bằng G-NGOAI.<br>2. Xem phần tử chứa thông báo.<br>3. Đăng nhập tiếp bằng G-KHOA. | Phần tử chứa thông báo nằm trong vùng có `aria-live`. Màu chữ là token `text-error-hover`. Sau bước 3 chỉ còn một thông báo: câu bị khóa. | AC3 |
| TC-1.4-13 | Web | Có TK-NV. | 1. Đăng nhập bằng G-TRUNG-EMAIL.<br>2. Bấm "Đăng nhập với Google" lần nữa. | Bước 1: ở lại màn Đăng nhập, dưới nút hiện đúng câu "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên." Bước 2: nút bấm được, bắt đầu đăng nhập lại. | AC3 |
| TC-1.4-14 | Web | Chưa đăng nhập. | Gây lỗi chung như TC-1.3-27 (xóa cookie giao dịch trước khi chọn tài khoản). | Ở lại màn Đăng nhập, dưới nút hiện đúng câu "Đăng nhập không thành công. Vui lòng thử lại hoặc liên hệ quản trị viên." Nút bấm thử lại được. | AC3 |
| TC-1.4-15 | Web | Chưa đăng nhập. | Bắt đầu đăng nhập, bấm Hủy trên màn chọn tài khoản giả lập. | Về màn Đăng nhập. Không hiện thông báo nào. | AC3 |
| TC-1.4-16 | Web | Chưa đăng nhập, không có refresh cookie. Công cụ: DevTools Network, ghi hình màn hình. | Mở thẳng `/cameras`. | Chuyển tới `/sign-in?returnTo=%2Fcameras`. Không thấy khung hay dữ liệu màn camera dù thoáng qua. Network không có request lấy dữ liệu camera thành công. | AC4 |
| TC-1.4-17 | Web | Chưa đăng nhập. | Mở thẳng `/`, rồi mở `/cameras?page=2`. | Lần lượt chuyển tới `/sign-in?returnTo=%2F` và `/sign-in` kèm `returnTo` là `/cameras?page=2`. | AC4 |
| TC-1.4-18 | Web | Có refresh cookie đã bị thu hồi (đăng xuất bằng HTTP client, giữ cookie trong trình duyệt). | Mở `/`. | Chuyển tới `/sign-in?returnTo=%2F`. Không hiện dữ liệu Trang chủ. | AC4 |
| TC-1.4-19 | Web | TK-SA đăng nhập, đang ở Trang chủ. Công cụ: DevTools Network. | 1. Tải lại trang (F5).<br>2. Đếm request `/api/auth/refresh`, xem thứ tự với `/api/me`. | Đúng một request `/api/auth/refresh`, sau đó `/api/me`. Người dùng vẫn ở Trang chủ, không bị về Đăng nhập. | AC5 |
| TC-1.4-20 | Web | TK-SA đăng nhập, đang ở `/cameras` (màn gọi nhiều API khi tải). Công cụ: DevTools Network. | Tải lại trang. | Chỉ có một request `/api/auth/refresh` dù nhiều nơi cần token cùng lúc. | AC5 |
| TC-1.4-21 | Web | TK-SA đăng nhập. Công cụ: DevTools Application, React DevTools nếu có. | 1. Xem Local Storage, Session Storage, IndexedDB.<br>2. Xem state của store Zustand. | Không nơi nào lưu họ tên, vai trò, mã quyền ngoài cache query `/me`. Store Zustand chỉ có access token và tùy chọn giao diện. | AC5 |
| TC-1.4-22 | Web | Có TK-NV. Chưa đăng nhập. | 1. Mở `/sign-in`.<br>2. Đăng nhập bằng G-NV. | Vào Trang chủ `/`. Header hiện "Xin chào, Nhân Viên A!". Không có breadcrumb, không có ô tìm kiếm. | AC6 |
| TC-1.4-23 | Web | Có TK-SA. Chưa đăng nhập. | 1. Mở `/cameras`, bị chuyển về Đăng nhập.<br>2. Đăng nhập bằng G-SA. | Vào đúng `/cameras`. | AC6 |
| TC-1.4-24 | Web | Có TK-NV. | Đăng nhập bằng G-NV. | Trang chủ chỉ có lời chào và câu "Tài khoản của bạn chưa được phân quyền. Vui lòng liên hệ quản trị viên." trong vùng `aria-live`. Không có card thống kê, khu Danh sách camera, mục menu chức năng. | AC7 |
| TC-1.4-25 | Web | Chưa có tài khoản `nv.b@momora.test`. | Đăng nhập lần đầu bằng G-B. | Tài khoản tự tạo. Trang chủ hiện như TC-1.4-24. | AC7 |
| TC-1.4-26 | Web | Có TK-SA. | Đăng nhập bằng G-SA. | Trang chủ có lời chào "Xin chào, Quản Trị Thử!". Không hiện câu chưa phân quyền. | AC8 |
| TC-1.4-27 | Web | Chưa đăng nhập. Công cụ: DevTools chế độ thiết bị, chỉnh chiều rộng. | 1. Mở `/sign-in` ở 1280px.<br>2. Đăng nhập bằng G-SA, xem Trang chủ ở 1280px.<br>3. Đổi sang 1440px. | 1280px: bố cục desktop giữ nguyên, có thanh cuộn ngang, không xếp chồng phần tử. 1440px: hiện đủ bố cục, không có thanh cuộn ngang. | AC9 |
| TC-1.4-28 | Web | Chưa đăng nhập. | 1. Mở `/sign-in`, chỉ dùng phím `Tab` tới nút "Đăng nhập với Google".<br>2. Nhấn `Enter`.<br>3. Quay lại `/sign-in`, `Tab` tới nút, nhấn `Space`. | Vòng focus thấy rõ trên nút. Cả `Enter` và `Space` đều bắt đầu đăng nhập. | AC10 |
| TC-1.4-29 | Web | TK-SA đăng nhập. | Trên Trang chủ, dùng `Tab` đi qua mọi nút và liên kết, kích hoạt bằng `Enter`. | Mọi nút, liên kết nhận focus theo thứ tự, vòng focus luôn thấy, kích hoạt được bằng bàn phím. | AC10 |
| TC-1.4-30 | Web | Công cụ: mã nguồn `apps/web`, `packages/i18n`. | 1. Đối chiếu các câu ở TC-1.4-01, 09, 10, 11, 24 với file khóa dịch tiếng Việt.<br>2. Tìm chuỗi tiếng Việt viết thẳng trong component màn Đăng nhập, Trang chủ. | Mọi câu hiển thị có khóa trong `packages/i18n`. Thông báo lỗi chọn theo mã lỗi. Không có chuỗi hiển thị viết thẳng trong component. | AC10 |

## Story 1.5: Phiên làm việc liền mạch và hết hạn an toàn

AC1 ân hạn khi dùng lại token vừa xoay · AC2 dùng lại token sau ân hạn · AC3 trần 24 giờ · AC4 thời hạn nghỉ (mặc định không giới hạn), header nền · AC5 làm mới khi access token hết hạn, nhiều tab · AC6 làm mới thất bại · AC7 xử lý 403 · AC8 giới hạn tần suất.

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-1.5-01 | Web | TK-SA đăng nhập, có refresh cookie R1. Công cụ: HTTP client. | 1. Gọi `POST /api/auth/refresh` bằng R1, `Origin` đúng; nhận R2.<br>2. Trong ân hạn, gọi lại bằng R1. | Bước 2 nhận 200, `Set-Cookie` có đúng giá trị R2. Phiên vẫn sống: gọi refresh bằng R2 thành công. | AC1 |
| TC-1.5-02 | Web | TK-SA đăng nhập, có R1. Công cụ: HTTP client (gửi song song, ví dụ hai lệnh `curl` chạy nền cùng lúc), `psql`. | 1. Gửi đồng thời hai request refresh cùng R1.<br>2. So `Set-Cookie` hai phản hồi, xem DB. | Hai phản hồi trả cùng một refresh token. DB chỉ có một token kế tiếp cho phiên. Phiên không bị thu hồi. | AC1 |
| TC-1.5-03 | Web | TK-SA đăng nhập, có R1. Công cụ: HTTP client, `psql`. | 1. Gọi refresh bằng R1, nhận R2.<br>2. Chờ quá ân hạn, gọi refresh bằng R1.<br>3. Gọi refresh bằng R2.<br>4. Kiểm audit. | Bước 2: 401. Bước 3: 401, cả phiên đã thu hồi. Audit có dòng thu hồi phiên, lý do dùng lại token. | AC2 |
| TC-1.5-04 | Web | TK-SA đăng nhập trên Web. Công cụ: `psql`, DevTools. | 1. Đặt hạn tuyệt đối của phiên về quá khứ (mô phỏng quá 24 giờ).<br>2. Bấm một liên kết bất kỳ trên Web.<br>3. Gọi `/api/auth/refresh` bằng HTTP client với cookie hiện tại. | `/api/me` hoặc API vừa gọi trả 401. Refresh trả 401. Web về màn Đăng nhập. Đăng nhập lại phải qua màn chọn tài khoản giả lập. | AC3 |
| TC-1.5-05 | Web | TK-SA đăng nhập. Công cụ: HTTP client, `psql`. | 1. Ghi hạn tuyệt đối của phiên.<br>2. Gọi refresh 5 lần liên tiếp, mỗi lần dùng cookie mới nhất.<br>3. Xem lại hạn tuyệt đối. | Hạn tuyệt đối không đổi sau các lần làm mới. Làm mới không kéo dài phiên quá 24 giờ kể từ lúc đăng nhập. | AC3 |
| TC-1.5-06 | Web | Thời hạn nghỉ không đặt (mặc định). TK-SA đăng nhập ở Trang chủ. Công cụ: DevTools Network. | 1. Không thao tác trong 30 phút (dài hơn nhiều lần thời hạn access token).<br>2. Bấm một liên kết. | Không về màn Đăng nhập. Request thành công, nếu cần thì làm mới token trước. Phiên vẫn sống. | AC4 |
| TC-1.5-07 | Web | Đặt thời hạn nghỉ 5 phút, khởi động lại API. TK-SA đăng nhập. | 1. Không thao tác trên Web quá 5 phút.<br>2. Bấm một liên kết. | Request kế tiếp nhận 401. Web về màn Đăng nhập. | AC4 |
| TC-1.5-08 | Web | Đặt thời hạn nghỉ 5 phút. TK-SA đăng nhập. | Bấm một liên kết khoảng mỗi 3 phút, kéo dài 15 phút. | Phiên vẫn sống suốt 15 phút. Không bị về màn Đăng nhập. | AC4 |
| TC-1.5-09 | Web | Đặt thời hạn nghỉ 5 phút. TK-SA đăng nhập, để tab mở. Công cụ: DevTools Network. | 1. Không thao tác. Quan sát các request làm mới tự động trong nền.<br>2. Quá 5 phút kể từ thao tác cuối, bấm một liên kết. | Request làm mới tự động mang header `X-Momora-Background: 1`. Bước 2 nhận 401, về màn Đăng nhập. Request nền không giữ phiên sống. | AC4 |
| TC-1.5-10 | Web | Đặt thời hạn nghỉ 5 phút. TK-SA đăng nhập, đã lấy access token. Công cụ: HTTP client. | 1. Gọi `GET /api/me` mỗi phút, mỗi lần kèm header `X-Momora-Background: 1`, kéo dài 6 phút.<br>2. Gọi `GET /api/me` không có header nền. | Bước 2 nhận 401. Request có header nền không tính là thao tác. | AC4 |
| TC-1.5-11 | Web | TK-SA đăng nhập ở `/cameras`. Công cụ: DevTools Network. | 1. Chờ quá thời hạn access token.<br>2. Bấm một thao tác gọi API. | Network: request đầu nhận 401, một request `/api/auth/refresh`, request được gửi lại đúng một lần và thành công. Người dùng không thấy gián đoạn. | AC5 |
| TC-1.5-12 | Web | TK-SA đăng nhập, mở hai tab cùng Web. Công cụ: DevTools Network ở cả hai tab. | 1. Chờ quá thời hạn access token.<br>2. Bấm thao tác gọi API ở hai tab gần như cùng lúc. | Tổng cả hai tab chỉ có một request `/api/auth/refresh`. Tab còn lại dùng token mới, không gọi làm mới. Phiên không bị thu hồi. Cả hai tab tiếp tục làm việc. | AC5 |
| TC-1.5-13 | Web | TK-SA đăng nhập, mở ba tab. Công cụ: DevTools Network. | Chờ quá thời hạn access token, tải lại cả ba tab cùng lúc. | Không có request refresh nào trả 401 do dùng lại token. Cả ba tab vẫn đăng nhập. | AC5 |
| TC-1.5-14 | Web | TK-SA đăng nhập ở `/cameras?page=2`. Công cụ: `psql`, DevTools. | 1. Đặt thời điểm thu hồi cho phiên trong DB.<br>2. Chờ quá thời hạn access token, bấm một thao tác. | Network: request nhận 401, refresh nhận 401, không gửi lại request lần nữa. Web về `/sign-in` kèm `returnTo` là `/cameras?page=2`. Access token trong bộ nhớ bị xóa. | AC6 |
| TC-1.5-15 | Web | Tiếp TC-1.5-14. | Đăng nhập lại bằng G-SA. | Về đúng `/cameras?page=2`. | AC6 |
| TC-1.5-16 | Web | TK-CAM đăng nhập, đang ở `/cameras`. Công cụ: `psql`, DevTools Network. | 1. Gỡ vai trò "Xem camera" của TK-CAM trong DB.<br>2. Bấm một thao tác gọi API camera. | API trả 403. Web ở lại màn hiện tại, không về Đăng nhập. Network có request `/api/me` mới. Sidebar không còn mục Quản lý camera. | AC7 |
| TC-1.5-17 | Web | Công cụ: HTTP client, biết ngưỡng giới hạn tần suất. | Gọi `GET /api/auth/google/start` liên tục vượt ngưỡng từ cùng một IP. | Request vượt ngưỡng nhận 429, body Problem Details. | AC8 |
| TC-1.5-18 | Web | Công cụ: HTTP client. | Lặp TC-1.5-17 với `/api/auth/google/callback` và `POST /api/auth/refresh`. | Request vượt ngưỡng ở mỗi endpoint nhận 429 Problem Details. | AC8 |
| TC-1.5-19 | Web | Công cụ: HTTP client đi qua proxy TLS. | Gọi `start` vượt ngưỡng, mỗi request gửi header `X-Forwarded-For` khác nhau (ví dụ `10.0.0.1`, `10.0.0.2`…). | Vẫn nhận 429 khi vượt ngưỡng. Đổi `X-Forwarded-For` không né được giới hạn. | AC8 |

## Story 1.6: Sidebar theo quyền và Đăng xuất

AC1 4 mã quyền Xem tạm · AC2 Sidebar mở rộng, menu theo quyền · AC3 thu gọn Sidebar, lưu `localStorage` · AC4 Sidebar khi chưa có vai trò · AC5 khối người dùng · AC6 Đăng xuất · AC7 chặn route theo quyền · AC8 nút theo quyền (kiểm bằng unit test) · AC9 thứ tự `Tab`, nhãn nút icon.

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-1.6-01 | Web | Công cụ: mã nguồn `packages/contracts`. | Tìm danh mục mã quyền. | Có 4 mã: `identity.staff-account.view`, `identity.customer-account.view`, `identity.role.view`, `camera.camera.view`. | AC1 |
| TC-1.6-02 | Web | TK-SA đăng nhập. Công cụ: HTTP client. | Gọi `GET /api/me`. | Danh sách mã quyền có đủ 4 mã ở TC-1.6-01. | AC1 |
| TC-1.6-03 | Web | TK-SA đăng nhập. Cửa sổ 1440px. Công cụ: DevTools Elements, Accessibility. | 1. Xem Sidebar.<br>2. Đo chiều rộng.<br>3. Xem tên truy cập của logo.<br>4. Từ `/cameras`, bấm logo. | Sidebar rộng 296px, có logo MOMORA, nút thu gọn, menu, khối người dùng. Logo có nhãn đọc "Trang chủ". Bấm logo về Trang chủ. | AC2 |
| TC-1.6-04 | Web | TK-SA đăng nhập. | Mở nhóm Quản lý tài khoản, xem toàn bộ menu. | Menu có: Quản lý tài khoản (Tài khoản nhân viên, Tài khoản khách hàng), Quản lý vai trò, Quản lý camera. | AC2 |
| TC-1.6-05 | Web | TK-CAM đăng nhập (chỉ có `camera.camera.view`). | Xem menu. | Chỉ có Quản lý camera. Không có nhóm Quản lý tài khoản, không có Quản lý vai trò. | AC2 |
| TC-1.6-06 | Web | TK-NS đăng nhập (chỉ có `identity.staff-account.view`). | Xem menu, mở nhóm Quản lý tài khoản. | Nhóm Quản lý tài khoản chỉ có Tài khoản nhân viên. Không có Tài khoản khách hàng, Quản lý vai trò, Quản lý camera. | AC2 |
| TC-1.6-07 | Web | TK-SA đăng nhập. | Lần lượt bấm từng mục menu chưa có màn đích (Tài khoản nhân viên, Tài khoản khách hàng, Quản lý vai trò). | Mỗi mục dẫn tới trang chung "Chức năng đang phát triển". | AC2 |
| TC-1.6-08 | Web | TK-SA đăng nhập, Sidebar mở rộng. Công cụ: DevTools Elements. | 1. Bấm nút thu gọn.<br>2. Đo chiều rộng.<br>3. Rê chuột lên một icon menu.<br>4. Dùng `Tab` focus vào icon khác, nhấn `Esc`. | Sidebar rộng 73px, chỉ còn icon. Tooltip tên menu hiện khi hover và khi focus. `Esc` đóng tooltip. Khối người dùng chỉ còn avatar. | AC3 |
| TC-1.6-09 | Web | TK-SA đăng nhập, Sidebar đã thu gọn. Công cụ: DevTools Application. | 1. Bấm sang màn khác qua menu.<br>2. Tải lại trang.<br>3. Mở Web trong tab mới.<br>4. Xem Local Storage. | Sidebar vẫn thu gọn sau khi chuyển màn, sau khi tải lại, ở tab mới. Local Storage có khóa lưu trạng thái thu gọn. | AC3 |
| TC-1.6-10 | Web | TK-SA đăng nhập, Sidebar đã thu gọn. Công cụ: DevTools Application, Console. | 1. Xóa khóa lưu trạng thái Sidebar trong Local Storage, tải lại trang.<br>2. Thu gọn lại, sửa giá trị khóa thành chuỗi không hợp lệ (ví dụ `abc{`), tải lại trang. | Cả hai lần Sidebar mở rộng 296px. Trang không lỗi, Console không có lỗi chưa xử lý. | AC3 |
| TC-1.6-11 | Web | TK-NV đăng nhập (chưa có vai trò). | Xem Sidebar. | Sidebar chỉ có logo, khối người dùng, Đăng xuất. Không có mục menu nào. | AC4 |
| TC-1.6-12 | Web | TK-SA đăng nhập. Công cụ: DevTools Accessibility. | Xem khối người dùng. | Avatar tròn có chấm xanh lá, chữ trong avatar là chữ cái đầu của họ tên. Có họ tên "Quản Trị Thử", email `sa@momora.test`, khớp `/me`. Icon Đăng xuất có nhãn "Đăng xuất". | AC5 |
| TC-1.6-13 | Web | TK-SA đăng nhập ở Trang chủ. Công cụ: DevTools Network, Application, `psql`. | 1. Bấm icon Đăng xuất.<br>2. Xem request, cookie, bảng phiên, audit. | Không có hộp xác nhận. Có `POST /api/auth/logout`. `Set-Cookie` xóa refresh cookie. Phiên trong DB có thời điểm thu hồi. Audit có dòng đăng xuất. Web về màn Đăng nhập mặc định, không thông báo lỗi. | AC6 |
| TC-1.6-14 | Web | TK-SA đăng nhập ở `/cameras`. | Bấm icon Đăng xuất. | Về màn Đăng nhập, không thông báo lỗi. | AC6 |
| TC-1.6-15 | Web | TK-SA đăng nhập, mở hai tab: tab A ở Trang chủ, tab B ở `/cameras`. | Ở tab A, bấm Đăng xuất. Chuyển sang tab B, không thao tác. | Tab B tự về màn Đăng nhập. Cache dữ liệu ở tab B bị xóa. | AC6 |
| TC-1.6-16 | Web | TK-SA đăng nhập, đi Trang chủ rồi `/cameras`. | 1. Bấm Đăng xuất.<br>2. Bấm Back của trình duyệt hai lần. | Không quay lại được Trang chủ hay `/cameras`. Không thấy dữ liệu của màn trước. Vẫn ở màn Đăng nhập. | AC6 |
| TC-1.6-17 | Web | Đã đăng xuất như TC-1.6-13, đã chép URL `/cameras`. | Dán URL `/cameras` vào thanh địa chỉ. | Chuyển tới `/sign-in?returnTo=%2Fcameras`. Phải đăng nhập lại. | AC6 |
| TC-1.6-18 | Web | TK-SA đăng nhập. Chép refresh cookie R1 và access token A1 trước khi đăng xuất. Công cụ: HTTP client. | 1. Bấm Đăng xuất trên Web.<br>2. Gọi refresh bằng R1, `Origin` đúng.<br>3. Gọi `GET /api/me` bằng A1 (còn hạn). | Cả hai nhận 401. | AC6 |
| TC-1.6-19 | Web | TK-SA đăng nhập, có R1. Công cụ: HTTP client, `psql`. | Gọi `POST /api/auth/logout` bằng R1 với `Origin: https://evil.test`. | Nhận 403 Problem Details. Phiên trong DB không bị thu hồi. Refresh bằng R1 với `Origin` đúng vẫn thành công. | AC6 |
| TC-1.6-20 | Web | TK-NV đăng nhập (chưa có vai trò). | Gõ thẳng `/cameras` vào thanh địa chỉ. | Chuyển về Trang chủ. Không hiện màn chặn hay thông báo lỗi. | AC7 |
| TC-1.6-21 | Web | TK-NS đăng nhập (không có `camera.camera.view`). | Gõ thẳng `/cameras` và một đường dẫn con của `/cameras`. | Cả hai lần chuyển về Trang chủ, không hiện màn chặn. | AC7 |
| TC-1.6-22 | Web | TK-NV đăng nhập. Công cụ: HTTP client. | Gọi thẳng API camera yêu cầu `camera.camera.view` bằng access token TK-NV. | Nhận 403. | AC7 |
| TC-1.6-23 | Web | Công cụ: CI, mã nguồn `apps/web`. Epic 1 chưa có màn có nút chỉnh sửa, không kiểm trên giao diện. | 1. Tìm unit test của helper kiểm mã quyền.<br>2. Xem kết quả CI gần nhất. | Có unit test cho trường hợp có quyền Xem mà không có quyền Chỉnh sửa: nút cần quyền Chỉnh sửa không hiện. Test chạy trong CI và đạt. | AC8 |
| TC-1.6-24 | Web | TK-SA đăng nhập, Sidebar mở rộng, ở Trang chủ. | Từ đầu trang, nhấn `Tab` liên tục, ghi thứ tự phần tử nhận focus. | Thứ tự: logo, nút thu gọn, các mục menu, Đăng xuất, rồi nội dung trang. Vòng focus luôn thấy. | AC9 |
| TC-1.6-25 | Web | TK-SA đăng nhập. Công cụ: DevTools Accessibility. | 1. Xem tên truy cập của nút thu gọn, nút Đăng xuất.<br>2. Thu gọn Sidebar, xem tên truy cập của nút mở rộng và các icon menu. | Mọi nút chỉ có icon đều có nhãn: "Thu gọn Sidebar", "Mở rộng Sidebar", "Đăng xuất"; icon menu có tên mục. | AC9 |

## Story 1.7: Vận hành khóa hoặc xóa tài khoản nhân viên có hiệu lực ngay

AC1 hàm đổi trạng thái thu hồi phiên, ghi audit trong một giao dịch · AC2 khóa nhân viên đang có phiên · AC3 mở khóa · AC4 xóa tài khoản, xóa lại tài khoản đã xóa · AC5 chưa phát `session.revoked` ở story này.

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-1.7-01 | Web | TK-NV2 đăng nhập trên hai trình duyệt (hai phiên). Công cụ: CLI trong container API, `psql`. | 1. Chạy `cli khoa` với email `nv.e@momora.test`.<br>2. Xem trạng thái, bảng phiên, audit. | Trạng thái Bị khóa. Cả hai phiên có thời điểm thu hồi. Audit có dòng: người thực hiện, trạng thái cũ Hoạt động, trạng thái mới Bị khóa. | AC1, AC2 |
| TC-1.7-02 | Web | TK-NV2 đăng nhập trên hai trình duyệt. Công cụ: CLI, `psql`. | 1. Chạy `cli xoa` với email `nv.e@momora.test`.<br>2. Xem trạng thái, bảng phiên, audit. | Trạng thái Đã xóa. Cả hai phiên bị thu hồi. Audit có dòng: người thực hiện, trạng thái cũ Hoạt động, trạng thái mới Đã xóa. | AC1, AC4 |
| TC-1.7-03 | Web | TK-NV2 đăng nhập, đang ở Trang chủ. Đã chép access token còn hạn và refresh cookie. Công cụ: CLI, HTTP client. | 1. Chạy `cli khoa` với `nv.e@momora.test`.<br>2. Gọi `GET /api/me` bằng access token cũ.<br>3. Gọi refresh bằng refresh cookie, `Origin` đúng. | Bước 2: 401. Bước 3: 401. | AC2 |
| TC-1.7-04 | Web | Tiếp TC-1.7-03. | Trên Web, bấm một liên kết bất kỳ. | Web về màn Đăng nhập. | AC2 |
| TC-1.7-05 | Web | TK-NV2 đã bị khóa. | Đăng nhập bằng G-NV2. | Ở lại màn Đăng nhập, hiện "Tài khoản của bạn đã bị khóa. Vui lòng liên hệ quản trị viên." | AC2 |
| TC-1.7-06 | Web | TK-NV2 đăng nhập. Công cụ: CLI, `psql`. | Chạy `cli khoa` với email `"  NV.E@Momora.Test "`. | Lệnh tìm đúng TK-NV2, khóa thành công. | AC2 |
| TC-1.7-07 | Web | TK-NV2 Bị khóa sau TC-1.7-03; còn giữ refresh cookie cũ. Công cụ: CLI, HTTP client, `psql`. | 1. Chạy `cli mo-khoa` với `nv.e@momora.test`.<br>2. Xem trạng thái, audit.<br>3. Gọi refresh bằng refresh cookie cũ.<br>4. Đăng nhập lại bằng G-NV2. | Trạng thái Hoạt động. Audit có dòng mở khóa. Bước 3: 401, phiên cũ không sống lại. Bước 4: đăng nhập thành công, vào Trang chủ. | AC3 |
| TC-1.7-08 | Web | TK-NV2 Đã xóa sau TC-1.7-02. Ghi lại số tài khoản. Công cụ: `psql`. | 1. Xem email của TK-NV2 trong DB.<br>2. Đăng nhập bằng G-NV2. | Email vẫn là `nv.e@momora.test`. Đăng nhập hiện "Tài khoản không tồn tại. Vui lòng liên hệ quản trị viên." Số tài khoản không đổi. | AC4 |
| TC-1.7-09 | Web | TK-KHOA (Bị khóa). Công cụ: CLI, `psql`. | Chạy `cli xoa` với `nv.khoa@momora.test`. | Trạng thái Đã xóa. Audit có dòng: trạng thái cũ Bị khóa, trạng thái mới Đã xóa. | AC4 |
| TC-1.7-10 | Web | TK-XOA (Đã xóa). Công cụ: CLI, `psql`. | 1. Chạy `cli mo-khoa` với `nv.xoa@momora.test`.<br>2. Xem exit code và trạng thái. | Lệnh từ chối, exit code khác 0. TK-XOA vẫn Đã xóa. | AC4 |
| TC-1.7-11 | Web | TK-XOA (Đã xóa). Ghi lại số dòng audit. Công cụ: CLI, `psql`. | 1. Chạy `cli xoa` với `nv.xoa@momora.test`.<br>2. Xem exit code, đầu ra lệnh.<br>3. Đếm dòng audit. | Lệnh báo tài khoản đã xóa, exit code 0. TK-XOA vẫn Đã xóa. Không thêm dòng audit. | AC4 |
| TC-1.7-12 | Web | TK-NV2 đăng nhập, đang ở Trang chủ, không thao tác. Công cụ: CLI, DevTools Network. | 1. Chạy `cli khoa` với `nv.e@momora.test`.<br>2. Quan sát tab trong 1 phút, không thao tác.<br>3. Bấm một liên kết. | Bước 2: không có sự kiện `session.revoked` gửi tới trình duyệt. Bước 3: request nhận 401, về màn Đăng nhập. | AC5 |

## Story 1.8: Web quản trị đạt Quy tắc bảo mật chung

AC1 header bảo mật ở mọi `location`, CSP · AC2 smoke test header trong CI · AC3 proxy tin cậy, IP thật · AC4 lint cấm chèn HTML · AC5 Problem Details và log không lộ thông tin.

| Mã | Nền tảng | Tiền điều kiện | Bước thực hiện | Kết quả mong đợi | AC liên quan |
|---|---|---|---|---|---|
| TC-1.8-01 | Web | Môi trường test chạy qua proxy TLS. Công cụ: `curl -sI`. | Lấy header phản hồi của `/`, `/sign-in`, một file trong `/assets/`, `/api/me` (không token), một đường dẫn không tồn tại. | Mọi phản hồi có `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`. | AC1 |
| TC-1.8-02 | Web | Công cụ: `curl -sI`. | Đọc giá trị `Content-Security-Policy` của `/`. | Có `script-src 'self'`, không có `'unsafe-inline'`, không có `'unsafe-eval'`. `frame-ancestors 'none'`, `object-src 'none'`, `base-uri 'none'`. | AC1 |
| TC-1.8-03 | Web | Công cụ: mã nguồn `infra/nginx/web`. | Mở cấu hình Nginx Web, xem mọi khối `location`. | Bốn header nằm trong một file include. Mọi `location` đều dùng file include đó. | AC1 |
| TC-1.8-04 | Web | Công cụ: DevTools Console. | 1. Mở `/sign-in`, đăng nhập bằng G-SA, vào Trang chủ.<br>2. Xem Console suốt quá trình. | Không có lỗi vi phạm CSP. Màn Đăng nhập, Trang chủ hiển thị đúng, đăng nhập hoạt động. | AC1 |
| TC-1.8-05 | Web | Trang HTML cục bộ có thẻ `<iframe src="https://<web test>/sign-in">`. | Mở trang HTML đó trong trình duyệt. | Iframe không hiển thị Web Momora. Console báo chặn do `frame-ancestors`. | AC1 |
| TC-1.8-06 | Web | Công cụ: CI. | Xem lần chạy CI gần nhất của nhánh chính. | Có bước smoke test header kiểm `/`, `/assets/`, `/api/`, kết quả đạt. | AC2 |
| TC-1.8-07 | Web | Nhánh thử bỏ `Referrer-Policy` khỏi file include. Công cụ: CI. | Mở PR từ nhánh thử, chờ CI chạy. | Smoke test header thất bại, chỉ ra header thiếu. CI không đạt. | AC2 |
| TC-1.8-08 | Web | Công cụ: HTTP client đi qua proxy TLS, `psql`. Biết IP thật của máy test. | 1. Gọi `GET /api/auth/google/start` với header `X-Forwarded-For: 203.0.113.9`.<br>2. Hoàn tất một lần đăng nhập bị từ chối bằng G-NGOAI, request callback cũng gửi `X-Forwarded-For: 203.0.113.9`.<br>3. Kiểm audit. | IP trong audit là IP thật của máy test, không phải `203.0.113.9`, không phải chuỗi nối hai IP. | AC3 |
| TC-1.8-09 | Web | Như TC-1.5-19. | Gọi `refresh` vượt ngưỡng, mỗi request đổi `X-Forwarded-For`. | Vẫn nhận 429. Giới hạn tần suất dùng IP thật. | AC3 |
| TC-1.8-10 | Web | Nhánh thử trong `apps/web` có một component dùng `dangerouslySetInnerHTML`, một component gán `innerHTML`. Công cụ: lệnh lint của repo, CI. | 1. Chạy lint cho `apps/web` trên máy.<br>2. Mở PR từ nhánh thử. | Lint báo lỗi ở cả hai chỗ. CI thất bại. | AC4 |
| TC-1.8-11 | Web | API chạy chế độ production (biến môi trường production trên môi trường test). Công cụ: HTTP client. | Gây lỗi bằng: body JSON hỏng gửi tới `POST /api/auth/refresh`; tham số sai kiểu tới một route camera bằng token TK-SA; đường dẫn `/api/khong-ton-tai`. | Mọi phản hồi là Problem Details. Không có stack trace, câu SQL, tên bảng, đường dẫn file, tên lớp nội bộ. | AC5 |
| TC-1.8-12 | Web | Đã chép access token, refresh cookie, URL callback có `code` của một lần đăng nhập. Công cụ: `docker compose logs api`, `docker compose logs web`. | 1. Đăng nhập, làm mới, đăng xuất trên Web.<br>2. Tìm trong log các giá trị đã chép và chuỗi `__Host-`, `Bearer `, `id_token`. | Log không chứa access token, refresh token, ID token, giá trị cookie. | AC5 |
