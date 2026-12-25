# Chạy kiểm thử AutoGara

Lượt mới nhất là ngày 24/12/2026: 37 ca TC-GD (34 Pass, 3 Fail), 82 ca gốc (78 Pass, 4 Fail), Dashboard 4/5, 17/17 ca hàm, xem [verification/2026-12-24](verification/2026-12-24/README.md). Tra kết quả ngày 14/12/2026 tại [hướng dẫn và log](verification/2026-12-14/README.md). Lượt này dùng Node.js và Playwright. Các lệnh Cypress dưới đây dùng để chạy lại bộ 82 ca và 5 ca Dashboard riêng. Lượt Cypress thật ngày 14/12/2026 (82 ca, 5 ca Dashboard, 17 Unit Test, c8) nằm ở [verification/2026-12-14-cypress](verification/2026-12-14-cypress/README.md).

## 1. Chuẩn bị mã nguồn và bộ kiểm thử

Cần Git, Node.js 22 trở lên và Internet. Để chạy Cypress theo mục 2, mở Docker Desktop. Để xem log có sẵn, chỉ cần mở thư mục verification.

1. Giải nén `GarageManagement_Cypress_Lab3_Fix.zip` vào một thư mục mới. Gói này có thư mục `tests`. Mở terminal tại thư mục chứa `tests`.
2. Lấy đúng phiên bản ứng dụng vào thư mục mới có tên `GarageManagement`. Chỉ đưa hai thư mục ứng dụng vào bản làm việc để tránh lẫn bộ test cũ.

```sh
git clone --branch test --no-checkout https://github.com/kimvux/Test---GarageManagement.git GarageManagement
cd GarageManagement
git restore --source=0119639d2322d3ef6d459f7c96dfcb71619d0d9f --worktree -- backend frontend
```

3. Dùng trình quản lý tệp sao chép thư mục `tests` vừa giải nén vào `GarageManagement`. Kiểm tra ba thư mục `backend`, `frontend` và `tests` nằm cùng cấp. Mở terminal trong `GarageManagement/tests`.
4. Kiểm tra 17 ca hàm bằng `node scripts/check-tests.js --unit ../backend/server.js`. Để chạy Cypress, tiếp tục với các lệnh dưới đây. Để tái hiện phép đo 14/12, làm theo [hướng dẫn riêng](verification/2026-12-14/README.md).

Tại **`tests/`**, chạy lần lượt:

```text
npm ci
npm run setup
npm test
```

`npm ci` cài đúng lockfile test. `setup` cài dependency backend, tạo `.env.test` nếu thiếu và xác minh Cypress. `npm test` tự kiểm tra cú pháp và mã TC trước khi chạy. **Không chạy npm tại gốc repo**, vì gốc không có `package.json`.

Linux cần Xvfb và thư viện hệ thống theo [prerequisite chính thức của Cypress](https://docs.cypress.io/app/get-started/install-cypress#Linux-Prerequisites). Nếu setup báo thiếu thư viện, cài prerequisite rồi chạy lại setup; không sửa spec để chữa lỗi môi trường.

## 2. Những lần sau

Mở Docker Desktop, vào `tests/`, chọn một lệnh. **Chỉ chạy một phiên tại một thời điểm**, vì các test cùng reset CSDL.

| Lệnh | Phạm vi | Số TC |
|---|---|---:|
| `npm run test:phase2` | TC-GD-01–37, đã chạy ngày 24/12/2026 | 37 |
| `npm test` | Bốn nhóm trong Test Case.xlsx, gồm cả ca ưu tiên P2/P3 | 82 |
| `npm run test:orders` | TC-ORD, API và UI | 22 |
| `npm run test:parts` | TC-PRT, API đúng mức trong PDF | 22 |
| `npm run test:invoices` | TC-INV, API và UI | 18 |
| `npm run test:auth` | TC-AUTH có sẵn | 20 |
| `npm run test:api` | Toàn bộ API | 77 |
| `npm run test:ui` | Đăng nhập, phiếu, hóa đơn | 5 |
| `npm run cy:open` | Mở cửa sổ Cypress để chọn spec, xem thao tác | Tùy chọn |
| `npm run test:dashboard` | 5 thẻ theo SRS §3.8.1 | 5 |
| `npm run check` | Cú pháp, vị trí, mã thiếu/trùng, helper | Không chạy app |

Trong `cy:open`: **E2E Testing → Electron/Chrome → spec**. Đóng Cypress để kết thúc phiên. Với chạy tự động, chờ `Run Finished`; Ctrl+C để dừng sớm. Không cần cài lại mỗi ngày, trừ khi đổi máy hoặc dependency.

PostgreSQL được giữ để lần sau khởi động nhanh. Muốn tắt container sau test: `npm run db:stop`.

## 3. Viết hoặc sửa test

Đặt API trong `tests/cypress/e2e/api/`, UI trong `tests/cypress/e2e/ui/`. [TRACEABILITY.md](TRACEABILITY.md) ghi đúng mã, dữ liệu, expected, mức và ưu tiên từng ca từ PDF.

- Tiêu đề bắt đầu bằng mã đúng hàng trong PDF, ví dụ `TC-PRT-13 – Nhập kho số lượng 0`; không gán mã cũ cho nội dung khác.
- Mỗi `beforeEach` gọi `cy.task('db:seed')`. UI thêm `cy.useLocalApi()` trước khi mở trang.
- Dùng C1/V1/O2/P1… từ seed. TC-ORD-20/21 và TC-INV-10/15 tự chuẩn bị tiền điều kiện, không phụ thuộc ca trước.
- Đối chiếu kết quả mong đợi với SRS AutoGara và Test Case.xlsx. Nếu ứng dụng sai, giữ assertion và ghi Bug Report. Chỉ chấp nhận nhiều kết quả khi PDF cho phép, như PRT06/08 và ORD05/16.
- Dùng `cy.api(method, url, body, token)` và `cy.apiLogin('quan_ly')` hoặc `cy.apiLogin('nhan_vien_le_tan')`; chỉ có hai vai trò này.
- Không mock response, không gọi Render/Neon, không cờ bật/tắt ghi DB, không `.skip/.only`, không bắt toàn bộ `uncaught:exception`. Chờ request/DOM, không dùng `cy.wait(5000)`.
- Khi thêm TC mới được duyệt, cập nhật danh mục ở `scripts/check-tests.js`, số lượng nhóm ở `scripts/run.js` và traceability. Danh mục tách 82 mã gốc, 5 mã Dashboard và 37 mã TC-GD để phát hiện thiếu/trùng hoặc mã tạm.

Ví dụ đã có trong bộ test; không thêm bản trùng:

```javascript
describe('Nhập kho API', () => {
  beforeEach(() => cy.task('db:seed'));

  it('TC-PRT-13 – Nhập kho số lượng 0', () => {
    cy.apiLogin('quan_ly').then(token => {
      cy.api('POST', '/api/parts/1/restock', { qty: 0 }, token)
        .then(res => {
          expect(res.status).to.eq(400);
          expect(res.body.error).to.eq('Số lượng không hợp lệ');
        });
    });
  });
});
```

Sau sửa: `npm run check`, chạy nhóm liên quan, ví dụ `npm run test:parts`. Trước bàn giao chạy `npm test`.

## 4. Đọc kết quả

| File | Nội dung |
|---|---|
| `reports/latest-results.md` | Tổng kết, từng TC và lỗi assertion |
| `reports/latest-results.csv` | Kết quả có mã TC, mở bằng Excel |
| `reports/latest-results.json` | Kết quả có cấu trúc |
| `cypress/screenshots/` | Ảnh khi Fail |
| `coverage/index.html` | Độ phủ backend c8 |

Báo cáo latest bị thay ở lần chạy sau; sao chép trước nếu cần giữ. Nếu Excel không tự tách CSV: **Data → From Text/CSV**, UTF-8, delimiter dấu phẩy. Kết quả bàn giao ở [VERIFICATION.md](VERIFICATION.md); lỗi ứng dụng ở [BUG_REPORT.md](BUG_REPORT.md).

Mã thoát 1 khi có Fail/Pending/Skipped. Assertion khác expected cần đọc cùng Bug Report. Lỗi cú pháp/compile, sai selector hay chuỗi lệnh Cypress phải được xử lý trong test trước khi kết luận lỗi sản phẩm.

Dùng Test Case.xlsx của báo cáo cuối kỳ để tra 82 mã gốc. Xem sheet TC-GD để tra 37 mã mới. Bản PDF trong references là tài liệu giữa kỳ. Xem thêm Lab 4 để tra 78 ca hệ thống.

## 5. Môi trường và seed

| Thành phần | Cấu hình test |
|---|---|
| PostgreSQL Docker | `autogara-test`, `postgres:16`, `127.0.0.1:5433` |
| Database | `autogara_test`, tài khoản local công khai `postgres/postgres` |
| Backend / Frontend | `http://localhost:3000` / `http://localhost:5500` |
| Cấu hình | `tests/.env.test`, mẫu `.env.test.example` |
| Quản lý / Lễ tân | `admin/admin123` / `letan1/letan123` |

Seed chỉ nhận DB local cổng 5433 tên `autogara_test`. Runner truyền môi trường test vào backend/Cypress, reset trước mỗi ca và cuối phiên, giải phóng cổng server khi xong.

| Ký hiệu | Sau seed |
|---|---|
| C1/V1 | Nguyễn Văn A; 51A-123.45, Toyota Vios |
| C2/V2 | Trần Thị B; 59B-678.90, Honda City |
| S1/S2/S3 | Thay dầu 200.000; Rửa xe 50.000; Sơn dặm 300.000, tạm ngưng |
| P1/P2/P3/P4 | Lọc dầu 10/5; Má phanh 5/5; Bugi 0/3; Dầu nhớt 6/5 |
| O1 | Tiếp nhận, rỗng, tổng 0 |
| O2 | Hoàn thành, S1×1 + P1×2, tổng 500.000, chưa hóa đơn |
| O3 | Đã thanh toán, S2×1, tổng 50.000, hóa đơn 1 |
| O4 | Hủy, tổng 0 |
| O5 | Đang sửa, P2×1, tổng 400.000 |

P1 sau seed vẫn tồn 10, theo dữ liệu mẫu. Xóa P2×1 khỏi O5 làm tồn P2 từ 5 lên 6; không tự trừ tồn seed theo các dòng phiếu đã có.

Khi chạy bộ UI bằng Cypress: `cy.useLocalApi()` chuyển tiếp request thật về local. Mở frontend thủ công bên ngoài Cypress không có chuyển hướng này. Mã sản phẩm được giữ nguyên; toàn bộ thay đổi test ở `tests/`.

## 6. Khắc phục lỗi chạy

| Thông báo | Cách xử lý |
|---|---|
| Không có package.json / lệnh test | Chuyển vào `GarageManagement/tests` |
| Docker chưa sẵn sàng / docker ENOENT | Cài/mở Docker Desktop, đợi Engine rồi chạy lại |
| Container autogara-test khác cấu hình | Đối chiếu bảng môi trường; runner không tự xóa container có sẵn |
| Cổng 3000/5500 bận | Ctrl+C server cũ, chạy lại cùng lệnh |
| Một phiên khác đang chạy | Đóng Cypress/runner trước; không chạy song song |
| Cannot find module | `npm ci`, rồi `npm run setup` tại tests |
| Thiếu Cypress binary | `npx cypress install`, `npx cypress verify` |
| Cypress tải/giải nén lỗi | `npx cypress cache clear`, `npx cypress install`, `npx cypress verify`; kiểm tra mạng nếu vẫn lỗi |
| PowerShell chặn npm.ps1 | Dùng CMD hoặc `npm.cmd` thay `npm` |
| expected 200 to equal 400/403 | Đọc kết quả và Bug Report; không đổi expected theo code để ép Pass |
| Chạy lại sau tắt máy | Mở Docker Desktop → vào tests → npm test |

Khi commit, đưa mã test, lockfile, hướng dẫn và verification vào Git. `.gitignore` đã loại node_modules, coverage, báo cáo phát sinh, ảnh và khóa phiên.

## Bổ sung ngày 24/12/2026

Dùng backend và frontend tại commit `0119639` của nhánh test. Thư mục SourceCode ở gói ngoài thuộc main. Không dùng dữ liệu demo. Sau khi thiết lập như mục 1, chạy `npm run check` để kiểm danh mục, sau đó chạy `npm run test:phase2` để thực thi 30 ca API và 7 ca giao diện. Cấu hình mới dùng 1366 × 768, quay video và cho phép thử lại một lần. Các thay đổi này không áp dụng hồi tố cho bằng chứng ngày 14/12.

Sao lưu reports/latest-results.*, ảnh, video và coverage vào thư mục theo ngày trước khi chạy nhóm tiếp theo. Đối chiếu mã ca, điền cột J–N trong TC-GD và cập nhật Test Report. Ca thất bại cần đối chiếu SRS và kiểm tra xem lỗi đã có mã chưa. Chỉ chuyển trạng thái sang Confirmed sau khi một thành viên khác tái hiện được lỗi.

Tệp verification/2026-12-14-cypress giữ nguyên kết quả lịch sử. Kết quả thực thi TC-GD, 82 ca gốc, Dashboard, 17 ca hàm, độ phủ và biên bản nghiệm thu F01–F08 ngày 24/12/2026 nằm ở verification/2026-12-24.
