# Lượt chạy Cypress và bằng chứng – 14/12/2026

Lượt này bổ sung phần còn thiếu của `verification/2026-12-14/` (ở đó ghi "Không có lượt Cypress mới"): chạy lại bằng **Cypress thật** 82 ca và 5 ca Dashboard, cùng 17 Unit Test và độ phủ c8. Log cũ được giữ nguyên, không ghi đè.

## Thông tin lượt chạy

| Mục | Giá trị |
|---|---|
| Ngày chạy | 14/12/2026, 17:38–17:49 (GMT+7); trong log là giờ UTC 10:38–10:49 |
| Repo, nhánh | `kimvux/Test---GarageManagement`, nhánh `test` |
| Commit đã chạy | `0119639d2322d3ef6d459f7c96dfcb71619d0d9f` |
| SHA-256 `backend/server.js` | `d33fc466773bffd7192381455c30b23ac36e72a51f8a5d69ed747da5d34184ab` |
| Bộ test | Thư mục `tests` trong `GarageManagement_Cypress_Lab3_Fix.zip`, **không sửa file nào** |
| Dựng thư mục | Theo mục 1 của `tests/README.md`: clone `--no-checkout`, `git restore --source=0119639… -- backend frontend`, chép `tests` vào |
| Node.js / Cypress | 22.23.5 / 13.17.0 (Electron, chạy qua Xvfb) |
| PostgreSQL | 16.15, `localhost:5433/autogara_test`, múi giờ UTC |
| Hệ điều hành | Ubuntu 24.04 x64 |

## Kết quả

| Nhóm | Lệnh | Tổng | Pass | Fail | Pending / Skipped | File kết quả |
|---|---|---:|---:|---:|---:|---|
| Unit Test | `node scripts/check-tests.js --unit ../backend/server.js` | 17 | 17 | 0 | 0 | `unit.log` |
| Cypress P1 (77 API + 5 UI) | `npm test` | 82 | 78 | 4 | 0 | `p1-results.md/.csv/.json`, `cypress-p1.log` |
| Dashboard riêng | `npm run test:dashboard` | 5 | 4 | 1 | 0 | `dashboard-results.md/.csv/.json`, `cypress-dashboard.log` |
| Hệ thống Lab 4 (chạy lại để đối chiếu) | `python ui.py` | 78 | 68 | 10 | 0 Blocked | `lab4-system/ui.jsonl` |

Các ca Fail của Cypress, đều là `AssertionError` (không có lỗi cú pháp, lỗi hook hay lỗi selector):

| Mã TC | Mã lỗi | Thực tế | Mong đợi | Ảnh |
|---|---|---|---|---|
| TC-AUTH-11 | BUG-AUTH-001 | `exp − iat` = 28800 giây (8 giờ) | 43200 giây (12 giờ) | `screenshots/TC-AUTH-11-failed.png` |
| TC-PRT-11 | BUG-PRT-007 | HTTP 200 | HTTP 404 | `screenshots/TC-PRT-11-failed.png` |
| TC-PRT-17 | BUG-PRT-010 | HTTP 200 | HTTP 404 | `screenshots/TC-PRT-17-failed.png` |
| TC-PRT-20 | BUG-PRT-012 | `min_stock` đọc lại = 5 | 0 | `screenshots/TC-PRT-20-failed.png` |
| TC-DASH-02 | BUG-DASH-001 | Không có thẻ Số xe | Thẻ Số xe = 2 | `screenshots/TC-DASH-02-failed.png` |

Kết quả trùng với `Test Case.xlsx` (78 Pass / 4 Fail) và với lượt Node.js/Playwright trong `verification/2026-12-14/`. Cả 5 lỗi là lỗi sản phẩm, giữ Fail, không sửa expected. Đối chiếu từng ca với SRS ở [DOI_CHIEU_SRS.md](DOI_CHIEU_SRS.md).

## Độ phủ c8 (backend/server.js)

| Lượt | Statements | Branches | Functions | Lines | Báo cáo HTML |
|---|---:|---:|---:|---:|---|
| 82 ca Cypress (`npm test`) | 81,98% | 74,5% | 85,71% | 81,98% | `coverage-html/index.html` |
| 5 ca Dashboard (chạy riêng) | 45,4% | 38,09% | 21,42% | 45,4% | `coverage-dashboard-html/index.html` |

Bản chữ: `c8.txt`, `c8-dashboard.txt`. Hai lượt là hai tiến trình backend riêng nên c8 không cộng dồn.

Con số 95,35% trong `verification/2026-12-14/c8.txt` đo trên 160 ca (77 API + 5 UI + 78 hệ thống). Lượt này chỉ đo 82 ca Cypress, không có 78 ca hệ thống (khách hàng, xe, lịch hẹn, báo cáo), nên thấp hơn. Hai số đo hai phạm vi khác nhau, không mâu thuẫn.

## Kiểm tra kỹ TC-AUTH-14, TC-INV-12, TC-INV-17

Ba ca đều Pass trên sản phẩm. Để chắc assertion mới thật sự bắt được lỗi (không Pass giả), đã chạy thêm trên **bản sao** sản phẩm bị cố ý làm sai; bản sao nằm ngoài thư mục chạy chính và không dùng cho kết quả ở trên.

| Mã TC | Assertion sau chỉnh sửa | Căn cứ SRS | Làm sai có chủ đích | Kết quả |
|---|---|---|---|---|
| TC-AUTH-14 | Đọc CSDL: mật khẩu `nv_moi` khớp `^\$2[ab]\$10\$` và khác mật khẩu gốc | §3.1.1 bcryptjs, salt round = 10 | Đổi cost 10 thành 8 | Fail đúng: `'$2a$08$…' to match /^\$2[ab]\$10\$/` |
| TC-INV-12 | Ít nhất 3 lựa chọn; nhãn bỏ biểu tượng phải có đúng Tiền mặt, Chuyển khoản, Thẻ | §3.7.1 "ít nhất ba phương thức" | Bỏ lựa chọn Thẻ | Fail đúng: `length at least 3 but got 2` |
| TC-INV-17 | So khớp chính xác 200000 / 300000 / 400000 sau khi bỏ dấu chấm và ký hiệu đ | §3.7.1 tổng hợp tiền dịch vụ, phụ tùng, giảm giá | Tiền dịch vụ hiển thị 1.200.000 đ | Fail đúng: `'1200000' to equal '200000'` |

Ghi chú: với TC-INV-17, cách cũ `contain '200.000'` sẽ Pass sai trong trường hợp 1.200.000; cách mới chặt hơn. "Ít nhất 3" ở TC-INV-12 đúng với câu chữ SRS. Log: `mutation-check/`.

## Khác biệt so với hướng dẫn trong README

- **Không dùng Docker.** Máy chạy không có Docker nên dùng PostgreSQL 16 cài trực tiếp, cùng cổng 5433, cùng database `autogara_test`, tài khoản `postgres/postgres`, múi giờ UTC như image `postgres:16`. Để runner gốc (`scripts/run.js`, không sửa) qua được bước `docker info`, đã đặt một lệnh `docker` giả chỉ trả lời "đã sẵn sàng". Mọi bước khác (kiểm tra 82 mã, seed trước mỗi ca, backend qua c8, frontend, Cypress) chạy nguyên bản.
- **Chạy trên Linux qua Xvfb**, không phải Windows có màn hình. Nên chạy lại `npm test` một lần trên máy có Docker Desktop nếu cần bằng chứng đúng từng chữ theo README.
- **Lab 4:** lượt đầu của `ui.py` cho M02_TC25 = Blocked vì backend được ghi log ra file khác tên `backend.log` (lỗi thao tác của người chạy, không phải lỗi script hay sản phẩm). Đã chạy lại toàn bộ với đúng tên file; lượt hợp lệ là `lab4-system/ui.jsonl`, lượt lỗi giữ ở `lab4-system/ui-attempt1-blocked-M02_TC25.jsonl` để minh bạch.

## Danh mục file

| File / thư mục | Nội dung |
|---|---|
| `unit.log` | 17 Unit Test, có thời điểm, phiên bản Node và SHA-256 của `server.js` |
| `cypress-p1.log`, `cypress-dashboard.log` | Toàn bộ log console của hai lượt Cypress |
| `p1-results.*`, `dashboard-results.*` | Pass/Fail từng ca, có commit và thời điểm |
| `screenshots/` | Ảnh Cypress chụp khi Fail (5 ảnh) |
| `coverage-html/`, `coverage-dashboard-html/`, `c8*.txt` | Độ phủ c8 |
| `mutation-check/` | Log kiểm tra hiệu lực của 3 assertion đã chỉnh |
| `lab4-system/` | 78 ca hệ thống chạy lại, log backend, ảnh và số đo cho M02_TC27, M02_TC28, HT14 |
| `DOI_CHIEU_SRS.md` | Đối chiếu các ca Fail với SRS |
