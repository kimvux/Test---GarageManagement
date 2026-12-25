# Lượt chạy và bằng chứng – 24/12/2026

Lượt này chạy bộ test trong gói (gồm 37 ca TC-GD mới) trên mã nhánh `test` tại commit `0119639`. Log các lượt 11/11, 26/11 và 14/12 được giữ nguyên, không ghi đè.

## Thông tin lượt chạy

| Mục | Giá trị |
|---|---|
| Ngày chạy | 24/12/2026, 12:25–12:29 (GMT+7); trong log là giờ UTC 05:25–05:29 |
| Người chạy | Nguyễn Lương |
| Repo, nhánh | `kimvux/Test---GarageManagement`, nhánh `test` |
| Commit đã chạy | `0119639d2322d3ef6d459f7c96dfcb71619d0d9f` (chỉ lấy `backend/` và `frontend/`) |
| SHA-256 `backend/server.js` | `d33fc466773bffd7192381455c30b23ac36e72a51f8a5d69ed747da5d34184ab` (trùng lượt 14/12) |
| Bộ test | Thư mục `tests` trong `GarageManagement_Cypress_Lab3_Fix.zip`, không sửa file `.cy.js`, `scripts/` hay cấu hình nào |
| Hệ điều hành | Ubuntu 24.04.5 LTS, x64, Xvfb |
| Node.js / Cypress | 22.23.5 / 13.17.0, Electron 118 headless, khổ 1366 × 768, quay video, thử lại 1 lần |
| CSDL | PostgreSQL 16.15 cài trực tiếp, `localhost:5433/autogara_test`, **không dùng Docker** |

Máy chạy không có Docker. Lệnh `docker` được thay bằng một tệp giả chỉ trả lời "đã sẵn sàng" để `scripts/database.js` đi tiếp tới PostgreSQL đã chạy sẵn ở cổng 5433. Mọi bước còn lại của runner (seed, backend có c8, frontend, Cypress, đếm số ca) chạy nguyên bản. Nên chạy lại trên Docker Desktop nếu cần bằng chứng theo đúng README.

Trong báo cáo JSON, trường `sourceCommit` ghi `unknown` vì thư mục làm việc dựng từ `git archive`, không có `.git`. Commit được xác nhận bằng SHA-256 của `server.js` ở trên.

## Kết quả

| Thứ tự | Lệnh | Tổng | Pass | Fail | Ca Fail | Thư mục |
|---|---|---:|---:|---:|---|---|
| 1 | `npm ci`, `npm run setup`, `npm run check` | – | Đạt | – | – | `01-npm-ci.log`, `02-setup.log`, `03-check.log` |
| 2 | `npm run test:phase2` | 37 | 34 | 3 | TC-GD-04, TC-GD-05, TC-GD-26 | `1-phase2/` |
| 3 | `npm test` | 82 | 78 | 4 | TC-AUTH-11, TC-PRT-11, TC-PRT-17, TC-PRT-20 | `2-npm-test/` |
| 4 | `npm run test:dashboard` | 5 | 4 | 1 | TC-DASH-02 | `3-dashboard/` |
| 5 | `node scripts/check-tests.js --unit ../backend/server.js` | 17 | 17 | 0 | – | `4-unit/` |

Pending 0, Skipped 0, Blocked 0. Cả 8 ca Fail đều Fail ở cả hai lần thử (cấu hình `retries: 1`). Không ca Pass nào phải nhờ lần thử lại. Kết quả 82 ca, Dashboard và 17 ca hàm trùng lượt 14/12.

Mỗi thư mục `1-…`, `2-…`, `3-…` có `cypress.log` (log gốc, còn các dòng cảnh báo của Chromium), `results.md/.csv/.json` (bản sao `reports/latest-results.*`), `c8.txt`, `coverage-html/`, `screenshots/` (ảnh ca Fail, lần 1 và lần 2) và `videos/`. Bằng chứng được sao ra ngay sau từng lệnh, trước khi lệnh kế tiếp xóa `reports/`, `coverage/`, ảnh và video.

## Độ phủ c8 của `backend/server.js`

| Phạm vi | Câu lệnh | Nhánh | Hàm | Báo cáo HTML |
|---|---:|---:|---:|---|
| `npm test` (82 ca) | **81,33%** | **74,27%** | 85,71% | `2-npm-test/coverage-html/index.html` |
| `npm run test:phase2` (37 ca) | 78,27% | 49,71% | 85,71% | `1-phase2/coverage-html/index.html` |
| `npm run test:dashboard` (5 ca) | 45,40% | 38,09% | 21,42% | `3-dashboard/coverage-html/index.html` |
| Gộp ba lượt (124 ca) | 86,72% | 75,61% | 85,71% | `5-coverage-gop-124-ca/index.html` |

Ngưỡng của Test Plan là câu lệnh ≥ 80% và nhánh ≥ 70%. Lượt 82 ca **đạt** cả hai. Con số gộp được tính bằng `c8 report` trên dữ liệu thô của ba lượt.

Câu lệnh của lượt 82 ca là 81,33%, thấp hơn 81,98% của ngày 14/12 dù cùng mã và cùng kết quả. Phần chênh là 7 dòng 254–260 của `server.js` (tạo tài khoản admin mặc định khi CSDL còn trống). Ngày 14/12 CSDL trống nên đoạn này chạy; ngày 24/12 tài khoản đã có sẵn nên không chạy.

## Ca Fail

Đối chiếu từng ca với SRS ở [DOI_CHIEU_SRS.md](DOI_CHIEU_SRS.md). Tóm tắt:

| Ca | Mã lỗi | Kết luận |
|---|---|---|
| TC-GD-04 | BUG-ORD-013 (mới) | Lỗi sản phẩm: phiếu Hoàn thành chuyển được về Đang sửa, trái Hình 3.4 |
| TC-GD-05 | BUG-ORD-014 (mới) | Lỗi sản phẩm: phiếu Hoàn thành hủy được, kho được cộng lại số phụ tùng đã dùng |
| TC-GD-26 | M02_TC27 (đã có ở Lab 4) | Lỗi sản phẩm: lễ tân gọi API doanh thu được trả 200 |
| TC-AUTH-11, TC-PRT-11, 17, 20, TC-DASH-02 | BUG-AUTH-001, BUG-PRT-007, 010, 012, BUG-DASH-001 | Lỗi cũ, tái hiện lại |

Không ca nào Fail do script. Không sửa expected, không sửa mã sản phẩm.

## Nghiệm thu F01–F08

Xem [nghiem-thu/BIEN_BAN.md](nghiem-thu/BIEN_BAN.md): 3 đạt (F03, F05, F07), 5 không đạt (F01, F02, F04, F06, F08). Chưa có người xác nhận chéo.
