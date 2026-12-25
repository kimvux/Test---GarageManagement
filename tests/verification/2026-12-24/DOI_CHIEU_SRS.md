# Đối chiếu các ca Fail ngày 24/12/2026 với SRS

SRS AutoGara 1.1. Mã ứng dụng: nhánh `test`, commit `0119639`. Mức độ là đề xuất của người chạy, chờ nhóm duyệt. Trạng thái các lỗi mới là New cho tới khi một thành viên khác tái hiện.

## Ba ca Fail của bộ TC-GD

### TC-GD-04 – Hoàn thành → Đang sửa · BUG-ORD-013 (mới)

- **Thao tác:** lễ tân gửi `PUT /api/repair-orders/2/status` với `{"status":"dang_sua"}`; PS0002 đang Hoàn thành.
- **Mong đợi:** HTTP 400, phiếu giữ Hoàn thành.
- **Thực tế:** HTTP 200, phiếu chuyển sang Đang sửa. Assertion: `expected 200 to equal 400`.
- **Căn cứ SRS:** mục 3.3, Hình 3.4 (sơ đồ State). Từ Hoàn thành chỉ có một cung đi tới Đã thanh toán; ô Hoàn thành ghi "khoá chỉnh sửa". Mục 3.3.2: phiếu ở trạng thái không cho phép chỉnh sửa thì phải từ chối cập nhật.
- **Nguyên nhân trong mã:** `ORDER_TRANSITIONS.hoan_thanh = ['dang_sua', 'huy']` (server.js dòng 118). Giao diện cũng đưa hai lựa chọn này vào ô trạng thái (script.js, `nextStatuses`).
- **Kết luận:** lỗi sản phẩm. Mức độ đề xuất: Medium. Ảnh hưởng: phiếu đã khóa có thể mở lại để thêm, xóa dịch vụ và phụ tùng.
- **Lưu ý cho nhóm:** phần chữ của mục 3.3 không liệt kê các chuyển đổi bị cấm, căn cứ duy nhất là Hình 3.4. Nếu nhóm muốn cho phép "mở lại phiếu để sửa tiếp" thì cần sửa SRS; khi đó ca này chuyển thành đúng thiết kế.

### TC-GD-05 – Hoàn thành → Hủy · BUG-ORD-014 (mới)

- **Thao tác:** lễ tân gửi `PUT /api/repair-orders/2/status` với `{"status":"huy"}`; PS0002 đang Hoàn thành, có Lọc dầu × 2.
- **Mong đợi:** HTTP 400, phiếu giữ Hoàn thành.
- **Thực tế:** HTTP 200, phiếu chuyển sang Hủy. Kiểm tra thêm ngoài Cypress: tồn Lọc dầu tăng từ 10 lên 12.
- **Căn cứ SRS:** Hình 3.4 chỉ có cung hủy từ Tiếp nhận và Đang sửa. Mục 3.3.1 cho hủy khi "khách hàng thay đổi quyết định hoặc xe không đủ điều kiện sửa chữa", là các tình huống trước khi sửa xong.
- **Kết luận:** lỗi sản phẩm, cùng nguyên nhân với BUG-ORD-013. Mức độ đề xuất: High, vì hủy phiếu đã sửa xong làm kho được cộng lại số phụ tùng đã lắp lên xe, tồn kho sai so với thực tế.

### TC-GD-26 – Chặn lễ tân xem doanh thu · M02_TC27 (đã có)

- **Thao tác:** lễ tân gửi `GET /api/reports/revenue?period=year`.
- **Mong đợi:** HTTP 403.
- **Thực tế:** HTTP 200, thân trả `[{"label":"2026","revenue":"50000","count":1}]`.
- **Căn cứ SRS:** mục 2.2 giao "Xem báo cáo doanh thu" cho Quản lý; mục 3.8.2: người không có quyền xem báo cáo thì hệ thống phải từ chối truy cập; mục 6.3: backend phải kiểm tra quyền.
- **Nguyên nhân trong mã:** ba route `/api/reports/dashboard`, `/api/reports/revenue`, `/api/reports/services` chỉ có `auth`, không có `adminOnly` (server.js dòng 976, 1002, 1056).
- **Kết luận:** lỗi sản phẩm, **trùng** lỗi M02_TC27 trong System Test Defect Log (Lab 4, mức Cao, 14/12). Dùng lại mã M02_TC27, không mở mã mới.

## Năm ca Fail cũ

Kết quả và thông báo lỗi trùng lượt 14/12; phần đối chiếu giữ nguyên như `verification/2026-12-14-cypress/DOI_CHIEU_SRS.md`.

| Ca | Mã lỗi | Thực tế ngày 24/12 |
|---|---|---|
| TC-AUTH-11 | BUG-AUTH-001 | `exp − iat` = 28800 giây, mong đợi 43200 |
| TC-PRT-11 | BUG-PRT-007 | Xóa dòng phụ tùng 99999 trả 200, mong đợi 404 |
| TC-PRT-17 | BUG-PRT-010 | Nhập kho mã 99999 trả 200, mong đợi 404 |
| TC-PRT-20 | BUG-PRT-012 | `min_stock` = 0 được lưu thành 5 |
| TC-DASH-02 | BUG-DASH-001 | Dashboard không có thẻ Số xe |

## Hai ca Pass cần đọc đúng phạm vi

- **TC-GD-16:** kỳ vọng "mặc định tiền mặt" lấy theo mã nguồn, SRS mục 3.7 không quy định mặc định. Pass chỉ xác nhận mã chạy đúng như mã viết.
- **TC-GD-32–37:** kiểm tra thuộc tính `min`, `max` của ô năm trên HTML. Pass không khẳng định API chặn năm ngoài 1990–2030.
