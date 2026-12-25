# Đối chiếu kết quả ngày 14/12/2026

Mã ứng dụng từ nhánh test 0119639 của kimvux/Test---GarageManagement. Dùng thư mục tests trong gói này để có các phép kiểm tra mới. Mỗi dòng JSON là một ca. Tìm theo id, đọc result, reason, trace và thời điểm UTC (cộng 7 giờ tại Việt Nam). Dữ liệu đều là mẫu.

- unit.log ghi 17 ca chạy hàm độc lập. api.jsonl ghi 77 ca chạy bằng Node.js và Chai, có dùng các spec API trong cypress/e2e/api. TC-AUTH-07 đọc CSDL trực tiếp nên không có HTTP.
- ui.jsonl gồm 78 mã hệ thống và 5 mã TC- của Test Case.xlsx. Một số ca dùng HTTP và SQL để tạo điều kiện thử và kiểm tra kết quả. Trace của trình duyệt chỉ gồm yêu cầu của trang. Xem reason và ui.py cho các kiểm tra riêng.
- first-run.jsonl gộp lượt đầu chạy theo từng nhóm. Lượt thứ hai chạy chung một backend, nạp lại dữ liệu trước mỗi ca. Hai lượt cho cùng trạng thái. Khi đóng trang có cảnh báo Target closed (playwright-stderr.txt). HT15 đã nhận HTTP 200 và có số đo trước khi đóng trang.
- c8.txt và coverage/index.html là độ phủ lượt thứ hai trên backend/server.js. Có thể bấm server.js để xem dòng và nhánh chưa chạy.
- Không chạy Cypress desktop ngày 14/12 vì tải phiên bản 13.17.0 trả HTTP 403. Muốn kiểm tra bằng Cypress, làm theo tests/README.md. Không ghi đè log cũ.
- HT14 kiểm tra cả giới hạn bề ngang lẫn chồng lấn. Tọa độ x vượt 390 px, hai nút không đè lên nhau. M02_TC28 dùng cách hiểu khoảng thời gian là khoảng ngày tùy chọn. Cần xác nhận lại tiêu chí này.

## Chạy lại tại máy thử

Chỉ dùng PostgreSQL cục bộ riêng cho kiểm thử. Script nạp lại dữ liệu, thay đổi tạm cột và trigger. Không trỏ tới dữ liệu thật. Tạo autogara_test tại localhost cổng 5433 theo .env.test.example. Dùng múi giờ UTC cho máy và CSDL. Sau khi chuẩn bị ba thư mục theo mục 1 của tests/README.md, dùng Bash tại tests để cài đặt. Không cần Cypress desktop cho lượt này. Giữ backend, frontend và tests cùng cấp.

Từ tests, dùng Node.js 24, Python 3.12 và PostgreSQL 16. Cài thêm Chai, Playwright và psycopg2. Hai script được chép ra tests để dùng đường dẫn tương đối. ui.py trong gói đã nhúng danh sách mã từ workbook và cho phép chọn trình duyệt bằng AG_CHROMIUM.

```sh
npm ci --prefix ../backend
export CYPRESS_INSTALL_BINARY=0
npm ci
npm install --no-save --package-lock=false chai@4.5.0
unset CYPRESS_INSTALL_BINARY
python -m pip install playwright psycopg2-binary
python -m playwright install chromium
cp verification/2026-12-14/{ui.py,api-run.cjs} .
node scripts/check-tests.js --unit ../backend/server.js
node scripts/frontend.js &
web=$!
node scripts/backend.js --coverage >backend.log 2>&1 &
be=$!
```

Khi backend.log báo sẵn sàng, chạy tiếp trong cùng cửa sổ Bash.

```sh
node scripts/seed.js
node api-run.cjs > new-api.jsonl
python ui.py > new-ui.jsonl
touch .stop-backend
wait "$be"
kill "$web"
```

Để chạy riêng, thay lệnh python ở trên bằng ví dụ `python ui.py HT10`. HT10 gây lỗi cập nhật tổng, HT11 gây lỗi xóa dòng, HT13 gây lỗi cập nhật trạng thái. Sau khi nhận HTTP 500, script gỡ trigger rồi đọc lần lượt trạng thái, tổng tiền, số dòng phụ tùng, tồn kho và số hóa đơn. M02_TC25 tạm đổi tên cột paid_at, tải báo cáo, kiểm tra log rồi trả lại tên cột. Nếu ngắt giữa chừng, tạo lại CSDL thử trước khi chạy tiếp.

Đăng nhập thử theo sheet Dữ liệu test. Dùng Lễ tân để tạo lịch trong Lịch hẹn và tìm xe theo biển số trong Xe. Dùng Quản lý để sửa Dịch vụ, xem Dashboard và chọn kỳ doanh thu trong Báo cáo. Với mỗi lỗi, tra ID trong Lab 4 hoặc Bug Report trước khi đối chiếu log.
