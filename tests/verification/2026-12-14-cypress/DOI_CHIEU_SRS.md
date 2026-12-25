# Đối chiếu các ca Fail với SRS – 14/12/2026

Nguồn: `Tài liệu đặc tả yêu cầu.docx` (SRS), `Test Case.xlsx`, `Lab4/System Test Case_Nhom 4.xls`, `Lab4/System Test Defect Log_Nhom 4.xls`, `Test Plan.docx`. Sản phẩm: nhánh `test`, commit `0119639`. Mọi ca dưới đây đã được chạy lại trong lượt này; kết quả trùng với Lab 4 và Test Case.xlsx.

Kết luận chung: **13 trên 14 ca Fail là lỗi sản phẩm có căn cứ rõ trong SRS, giữ Fail.** Riêng **M02_TC28** phụ thuộc cách hiểu một câu trong SRS và cần nhóm chốt. Không ca nào Fail do lỗi script, nên không sửa script và không sửa expected.

## Ba ca cần chú ý

### M02_TC27 – Lễ tân xem được báo cáo doanh thu → lỗi sản phẩm, giữ Fail

- **SRS:** §2.2 xếp "Xem báo cáo doanh thu" và "Thống kê dịch vụ" vào vai trò Quản lý. §3.8.2: "Nếu người dùng không có quyền xem báo cáo, hệ thống phải từ chối truy cập." §6.3: "Backend phải kiểm tra quyền truy cập thay vì chỉ dựa vào giao diện Frontend."
- **Thực tế:** đăng nhập `letan1`, `GET /api/reports/revenue?period=year` trả **HTTP 200** kèm `[{"label":"2026","revenue":"50000","count":1}]`. `GET /api/reports/services` cũng trả 200 kèm doanh thu từng dịch vụ. Giao diện có ẩn mục Báo cáo với Lễ tân, nhưng backend không chặn.
- **Nguyên nhân trong mã:** các route `/api/reports/revenue` và `/api/reports/services` chỉ gắn `auth`, thiếu `adminOnly`.
- **Đánh giá:** expected của ca khớp đúng SRS. Mức Cao / P1 trong Defect Log là hợp lý vì lộ số liệu kinh doanh.
- **Bằng chứng:** `lab4-system/ui.jsonl` (id `M02_TC27`), `lab4-system/doi-chieu-3-ca.json`, `lab4-system/screenshots/M02_TC27-le-tan-khong-co-menu-bao-cao.png`.

### M02_TC28 – Lọc báo cáo theo khoảng ngày tùy chọn → SRS chưa đủ rõ, cần nhóm chốt

- **SRS:** §3.8.1: "Hệ thống phải cung cấp báo cáo doanh thu theo: Ngày, Tháng, Năm" và "Người dùng có quyền xem báo cáo có thể chọn khoảng thời gian để lọc doanh thu." §5.1 mô tả màn hình Báo cáo là "Doanh thu theo ngày/tháng, top dịch vụ".
- **Expected của ca:** có ô từ ngày – đến ngày, lọc 15–16/10/2026 ra 200.000 đ.
- **Thực tế:** bộ lọc gồm ô chọn kỳ (Theo ngày / Theo tháng / Theo năm), ô chọn tháng và ô nhập năm. **Không có ô chọn ngày nào** (0 ô `type=date`).
- **Đánh giá:** SRS không viết "từ ngày đến ngày". Câu "chọn khoảng thời gian" có hai cách hiểu:
  1. *Chọn kỳ* (một tháng hoặc một năm): sản phẩm đã đáp ứng. Khi đó expected của M02_TC28 vượt quá SRS, cần viết lại ca theo kỳ (ví dụ chọn tháng 10/2026, mong đợi 3 dòng 14, 15, 16/10 tổng 300.000 đ).
  2. *Khoảng ngày bất kỳ*: sản phẩm thiếu chức năng, Fail là lỗi sản phẩm.
- **Đề xuất:** giữ nguyên Fail với trạng thái "Chờ chốt SRS" như Defect Log đang ghi, không tự đổi expected. Người phụ trách SRS chốt một trong hai cách hiểu; chỉ khi chốt cách 1 mới viết lại ca và chạy lại.
- **Bằng chứng:** `lab4-system/ui.jsonl` (id `M02_TC28`: "Số trường chọn ngày 0"), `lab4-system/doi-chieu-3-ca.json`, `lab4-system/screenshots/M02_TC28-bo-loc-bao-cao-desktop.png`.

### HT14 – Bộ lọc báo cáo trên điện thoại 390 × 844 → lỗi sản phẩm (giao diện), giữ Fail

- **SRS:** §2.3: "Thiết bị sử dụng: máy tính bàn, laptop, điện thoại di động." §5.1: giao diện "dễ đọc trên mọi kích cỡ màn hình". §6.1: giao diện rõ ràng, dễ sử dụng. SRS **không** nêu con số 390 px; khổ 390 × 844 và tiêu chí "nằm trọn trong chiều rộng" lấy từ Test Plan ("khổ desktop 1366×768 và di động 390×844").
- **Số đo lại (chưa cuộn):** sidebar chiếm 0–220 px, vùng nội dung chỉ còn 170 px. Ô chọn kỳ ở x = 322–452, ô năm ở **x = 460–590**, nút Tải ở **x = 598–645**, đều vượt mép 390 px. Sản phẩm chỉ có một `@media` (cho chi tiết phiếu), không có bố cục riêng cho điện thoại.
- **Vẫn dùng được:** vùng nội dung có `overflow-x: auto`; sau khi vuốt ngang 255 px thì ô năm về x = 205–335, nút Tải về x = 343–390, hai nút không đè nhau, nhập năm 2026 và tải được báo cáo ("12/2026 · 50.000 đ · 1").
- **Đánh giá:** mô tả trong Defect Log đúng với số đo. Có căn cứ SRS (điện thoại là thiết bị mục tiêu, §2.3), còn ngưỡng đo là của Test Plan. Mức Thấp / P3 hợp lý vì chức năng vẫn hoàn thành được. Trạng thái "Cần kiểm tra lại" có thể chuyển thành "Tái hiện được".
- **Lưu ý khi đo:** lệnh click/fill của Playwright tự cuộn phần tử vào khung nhìn, nên nếu đo sau khi thao tác sẽ ra tọa độ đã cuộn (205 và 343) và dễ kết luận nhầm là Pass. `ui.py` đo đúng vì cuộn về bảng trước khi đo; số đo ở trên lấy trước mọi thao tác.
- **Bằng chứng:** `lab4-system/ui.jsonl` (id `HT14`), `lab4-system/doi-chieu-3-ca.json`, `lab4-system/screenshots/HT14-390x844-chua-cuon.png` và `HT14-390x844-sau-khi-cong-cu-tu-cuon.png`.

## Các ca Fail còn lại của Lab 4

| Mã | Thực tế chạy lại | Căn cứ SRS | Kết luận |
|---|---|---|---|
| M01_TC24 | Tạo được 2 lịch cùng xe A1, cùng 9h30 | §3.6.2: "cảnh báo và không lưu lịch nếu thời gian hẹn không hợp lệ hoặc trùng lịch" | Lỗi sản phẩm, giữ Fail |
| KH10 | Tìm 51A-123.45 chỉ hiện xe và chủ xe, không có PS0001, PS0002 | §3.2.1: "Khi tra cứu xe theo biển số, hệ thống phải tự động hiển thị lịch sử sửa chữa" | Lỗi sản phẩm, giữ Fail |
| HT07 | API trả 401, giao diện chỉ hiện "Token không hợp lệ", không về màn hình đăng nhập | §3.1.2: "Nếu token không tồn tại hoặc bị hết hạn, hệ thống phải yêu cầu đăng nhập lại" | Lỗi sản phẩm, giữ Fail |
| M02_TC26 (= TC-DASH-02) | Dashboard có 6 thẻ, không có thẻ Số xe | §3.8.1: Dashboard hiển thị "Số xe" | Lỗi sản phẩm, giữ Fail |
| M02_TC25 | Báo cáo trả HTTP 500, log backend không thêm ký tự nào | §3.8.2: "Khi tổng hợp báo cáo thất bại, hệ thống phải ghi lại lỗi để có thể tra cứu" | Lỗi sản phẩm, giữ Fail |
| DV05 | Form Sửa dịch vụ không có điều khiển bật/tắt, không tạm ngưng được Rửa xe | §3.4.1: tạm ngưng bằng `active = false`; §5.1: màn hình Dịch vụ có "bật/tắt trạng thái hoạt động" | Lỗi sản phẩm, giữ Fail |
| DV06 | Cùng nguyên nhân, không bật lại được Sơn dặm | §5.1 như trên | Lỗi sản phẩm, giữ Fail |

Ghi chú DV05/DV06: API `PUT /api/services/:id` có nhận trường `active`; lỗi nằm ở giao diện thiếu điều khiển.

## Các ca Fail của Test Case.xlsx (Cypress)

| Mã TC | Thực tế | Căn cứ SRS | Kết luận |
|---|---|---|---|
| TC-AUTH-11 | Token sống 28800 giây | §3.1.1: "JWT có hiệu lực 12 giờ kể từ lúc phát hành" | Lỗi sản phẩm, giữ Fail. Căn cứ rõ nhất trong nhóm |
| TC-PRT-17 | Nhập kho cho mã 99999 trả 200 "Đã nhập thêm 5 vào kho" dù không có gì được cập nhật | §3.5.2: "Nếu dữ liệu nhập kho không hợp lệ, hệ thống phải thông báo lỗi" | Lỗi sản phẩm, giữ Fail |
| TC-PRT-20 | Gửi `min_stock = 0`, đọc lại ra 5 | §3.5.1 quản lý "Mức tồn tối thiểu"; §4.2 `min_stock` mặc định 5 chỉ áp dụng khi không gửi giá trị | Lỗi sản phẩm, giữ Fail |
| TC-PRT-11 | Xoá dòng phụ tùng 99999 không tồn tại trả 200 | §6.4: "Các thao tác không hợp lệ phải bị từ chối" | Lỗi sản phẩm, giữ Fail. Xem ghi chú |
| TC-DASH-02 | Không có thẻ Số xe | §3.8.1 | Lỗi sản phẩm, giữ Fail |

Ghi chú TC-PRT-11: SRS không có câu riêng cho "xoá dòng phụ tùng không tồn tại" và không nêu mã 404; mục §3.5.2 chỉ nói về thiếu tồn kho, dữ liệu nhập kho và transaction. Căn cứ là quy định chung ở §6.4. Dữ liệu không bị sai (kho và tổng phiếu giữ nguyên), nên đây là ca có căn cứ SRS yếu nhất; mức Medium là vừa phải.

## Việc cần người quyết định

1. **M02_TC28:** chốt cách hiểu "chọn khoảng thời gian" ở §3.8.1 (chọn kỳ hay khoảng ngày bất kỳ).
2. **HT14:** có đổi trạng thái trong Defect Log từ "Cần kiểm tra lại" sang "Tái hiện được" hay không.
