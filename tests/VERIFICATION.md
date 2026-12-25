# AutoGara · 24/12/2026 · test 0119639

[Bằng chứng và hướng dẫn](verification/2026-12-24/README.md) · [Đối chiếu các ca Fail với SRS](verification/2026-12-24/DOI_CHIEU_SRS.md) · [Biên bản nghiệm thu F01–F08](verification/2026-12-24/nghiem-thu/BIEN_BAN.md). Người chạy: Nguyễn Lương. Chưa xác nhận chéo.

| Nhóm | Tổng | Pass | Fail |
|---|---:|---:|---:|
| TC-GD (30 API, 1 E2E, 6 biên HTML) | 37 | 34 | 3 |
| Cypress P1 (77 API + 5 UI) | 82 | 78 | 4 |
| Dashboard riêng | 5 | 4 | 1 |
| Unit Test | 17 | 17 | 0 |
| Nghiệm thu F01–F08 | 8 | 3 | 5 |

Pending 0, Skipped 0, Blocked 0. TC-GD Fail ở 04, 05 (BUG-ORD-013, BUG-ORD-014, mới) và 26 (trùng M02_TC27). Năm ca Fail còn lại trùng lượt 14/12. c8 trên 82 ca: 81,33% câu lệnh, 74,27% nhánh, đạt ngưỡng 80% và 70%. Gộp 124 ca Cypress: 86,72% và 75,61%. Lượt này dùng PostgreSQL 16 cục bộ thay cho Docker.

# AutoGara · 14/12/2026 · test 0119639

[Hướng dẫn và bằng chứng](verification/2026-12-14/README.md) · 17/17 hàm đạt. Node.js chạy 77 ca API (73 đạt). Playwright chạy 5 ca giao diện (5 đạt) và 78 ca hệ thống (68 đạt). Dashboard nằm trong 78 ca. c8 đo server.js trên 160 ca ngoài bộ hàm. Lượt Cypress cùng ngày ở mục ngay dưới.

## Bổ sung 14/12/2026: lượt Cypress thật

[Bằng chứng và hướng dẫn](verification/2026-12-14-cypress/README.md) · [Đối chiếu các ca Fail với SRS](verification/2026-12-14-cypress/DOI_CHIEU_SRS.md). Cùng commit `0119639`, bộ test trong gói này không sửa file nào.

| Nhóm | Tổng | Pass | Fail |
|---|---:|---:|---:|
| Unit Test | 17 | 17 | 0 |
| Cypress P1 (77 API + 5 UI) | 82 | 78 | 4 |
| Dashboard riêng | 5 | 4 | 1 |
| Hệ thống Lab 4 (chạy lại bằng `ui.py`) | 78 | 68 | 10 |

Pending 0, Skipped 0, Blocked 0. Fail của Cypress: TC-AUTH-11, TC-PRT-11, TC-PRT-17, TC-PRT-20 và TC-DASH-02, đều là lỗi sản phẩm. c8 trên 82 ca Cypress: 81,98% dòng, 74,5% nhánh (95,35% ở dòng trên đo trên 160 ca, gồm cả 78 ca hệ thống). TC-AUTH-14, TC-INV-12 và TC-INV-17 Pass và đã được thử ngược trên bản sao làm sai có chủ đích. Lượt này dùng PostgreSQL 16 cục bộ thay cho Docker; chi tiết trong README của thư mục bằng chứng.

# Xác minh bản sửa theo Test Case.xlsx.pdf – 11/11/2026

Repo nguồn: `kimvux/Test---GarageManagement`, nhánh `test`, commit `a408c91f5234dc74e0de913095ca53d7a79e9156`. Mã backend/frontend giữ nguyên. Thay đổi nằm trong `tests/`.

## Lượt chạy lại sau khi sửa ứng dụng – 26/11/2026

Sau khi nhánh `main` sửa các lỗi nghiệp vụ (commit `ea8a671`) và được merge vào `test` (`90ce04d`), bộ test được chạy lại toàn bộ. Mã `backend/` và `frontend/` trong nhánh này **đã khác** lượt 11/11/2026; phần bên dưới mô tả lượt cũ.

| Nhóm | Tổng | Pass | Fail |
|---|---:|---:|---:|
| P1 (82 mã trong PDF) | 82 | **78** | 4 |
| Dashboard bổ sung (chạy riêng) | 5 | 4 | 1 |

**Pending 0, Skipped 0.** So với lượt 11/11/2026 (43 Pass / 39 Fail): 35 lỗi đã được sửa và Pass lại. Fail còn lại đều là `AssertionError` ở lỗi nhỏ được giữ lại có chủ đích, assertion không bị sửa để cho qua:

| Mã TC | Mã lỗi | Hiện trạng |
|---|---|---|
| TC-AUTH-11 | BUG-AUTH-001 | Token hết hạn sau 8 giờ, SRS yêu cầu 12 giờ |
| TC-PRT-11 | BUG-PRT-007 | Xoá dòng phụ tùng không tồn tại trả 200, mong đợi 404 |
| TC-PRT-17 | BUG-PRT-010 | Nhập kho phụ tùng không tồn tại trả 200, mong đợi 404 |
| TC-PRT-20 | BUG-PRT-012 | `min_stock = 0` bị lưu thành 5 |
| TC-DASH-02 | BUG-DASH-001 | Dashboard chưa có thẻ Số xe (nhóm bổ sung) |

Thay đổi trong `tests/` ở lượt này: `cypress/support/commands.js` — lệnh `loginLocal` chỉ chờ request `/api/users` khi đăng nhập bằng Quản lý. Danh sách nhân viên nay chỉ dành cho Quản lý (TC-AUTH-18) nên giao diện không còn gọi API này với Lễ tân; nếu vẫn chờ, các test UI đăng nhập bằng Lễ tân sẽ treo ở hook. Không sửa expected hay assertion của TC nào.

Bằng chứng: [P1 JSON](verification/2026-11-26/p1-results.json), [P1 Markdown](verification/2026-11-26/p1-results.md), [P1 CSV](verification/2026-11-26/p1-results.csv), [Dashboard](verification/2026-11-26/dashboard-results.md).

Môi trường lượt này: Linux x64, Node 22.23.5, Cypress 13.17.0 (Electron, Xvfb), PostgreSQL 16 cài trực tiếp trên máy (cổng 5433, database `autogara_test`, **không dùng Docker**). Runner gốc `scripts/run.js` bắt buộc bật container Docker nên lượt này dùng bản sao chỉ bỏ bước `up()`; mọi bước còn lại (seed, backend, frontend, Cypress, kiểm tra 82 mã) giữ nguyên. Nên chạy lại `npm test` trên Docker Desktop để có bằng chứng theo đúng quy trình trong README.

---

# Lượt 11/11/2026 (trước khi sửa ứng dụng)

## Kết quả thực chạy

Bộ chính gồm **đúng 82 mã duy nhất trong PDF**: AUTH20, ORD22, PRT22, INV18. Hai lượt chạy toàn bộ cho cùng tập Pass/Fail. Không chỉ đếm số lượng: danh mục trong `scripts/check-tests.js` đối chiếu từng mã với đúng file API/UI, phát hiện thiếu, trùng, sai vị trí hoặc spec thừa.

| Spec | Tổng | Pass | Fail |
|---|---:|---:|---:|
| `ui/invoices.cy.js` | 3 | 2 | 1 |
| `ui/login.cy.js` | 1 | 1 | 0 |
| `ui/orders.cy.js` | 1 | 1 | 0 |
| `api/auth.cy.js` | 19 | 15 | 4 |
| `api/invoices.cy.js` | 15 | 6 | 9 |
| `api/orders.cy.js` | 21 | 9 | 12 |
| `api/parts.cy.js` | 22 | 9 | 13 |
| **Tổng** | **82** | **43** | **39** |

**Pending 0, Skipped 0.** Toàn bộ 39 lỗi trong báo cáo là `AssertionError` đối chiếu ứng dụng với expected của PDF. Không ghi nhận lỗi cú pháp, compile spec, Cypress command hoặc hook làm bỏ qua các ca sau. Đây là kết quả tại môi trường được mô tả dưới đây; không cam kết mọi môi trường đều không có lỗi.

Ví dụ phân biệt rõ: PRT03 rollback kho đúng nhưng API trả500 thay vì400; INV09 trả500 thay vì400 nhưng INV10 kiểm tra rollback hóa đơn **Pass**. Không kết luận “tạo hóa đơn trùng” chỉ từ việc sai mã HTTP. Xem [BUG_REPORT.md](BUG_REPORT.md) cho từng ca.

Bằng chứng: [P1 JSON](verification/2026-11-11/p1-results.json), [P1 Markdown](verification/2026-11-11/p1-results.md), [P1 CSV](verification/2026-11-11/p1-results.csv). CSV có mã TC, trạng thái và lỗi thực tế để mở bằng Excel.

## Môi trường

| Thành phần | Đã dùng |
|---|---|
| Hệ điều hành | Linux Debian13, x64 |
| Node / Cypress | 24.22.1 / 13.17.0 |
| Browser | Electron118 đi kèm Cypress, headless; Xvfb |
| Docker Engine | 29.9.2, daemon local |
| PostgreSQL | Container `autogara-test`, image `postgres:16`, PostgreSQL16.15 |
| Database | Local `127.0.0.1:5433/autogara_test` |
| Backend / UI | Express và giao diện thật, localhost3000/5500 |
| API UI | `cy.useLocalApi()` chuyển tiếp request thật, không stub response |

Đã thực hiện tải image, tạo container bằng `npm run db:up`, `npm ci`, `npm run setup` và chạy `npm test` qua runner nguyên bản. Lượt đầu cố ý truyền URL cũ `CYPRESS_baseUrl=https://example.invalid` và `CYPRESS_apiUrl=https://example.invalid`; runner loại cấu hình cũ và vẫn chạy đủ 82 ca local. Không gọi API Render hoặc CSDL Neon.

Môi trường cloud thiếu Xvfb và không cho ghi cấu hình Cypress vào home. Đã tải các gói Debian chính thức, kiểm tra SHA256, giải nén Xvfb vào thư mục scratch và cấu hình `PATH`, `XDG_CONFIG_HOME`, `XDG_CACHE_HOME`, `CYPRESS_CACHE_FOLDER` cho phiên xác minh. Đây là thiết lập riêng của môi trường kiểm chứng, không thêm đường dẫn cloud vào mã test hoặc yêu cầu người dùng Windows/macOS làm theo.

## Kiểm tra trước bàn giao

- Cú pháp 21 file JavaScript đạt; 82 mã PDF đúng vị trí, không thiếu/trùng; 5 ca dashboard bổ sung được loại khỏi lệnh chính.
- Không `.skip/.only`, helper API cũ, vai trò kỹ thuật hoặc live-smoke. UI có seed và `cy.useLocalApi()`.
- Tiền điều kiện liên quan ca trước được dựng lại độc lập trong ORD20/21 và INV10/15.
- Sau cleanup: CSDL trở về seed, P1 tồn 10; cổng3000/5500 đóng. PostgreSQL được giữ để lần sau chạy nhanh.
- c8 của lượt toàn bộ: Statements/Lines 81,65%; Branches 73,55%; Functions 100%. Coverage chỉ đo backend/server.js, không chứng minh ứng dụng đạt yêu cầu.
- `git diff --check` đạt; không có thay đổi trong `backend/` hoặc `frontend/`.

Windows CMD/PowerShell, macOS và chế độ tương tác Cypress Open chưa được thực thi trong phiên Linux này. Các lệnh chạy trong hướng dẫn dùng Node và Docker CLI tương thích nhiều nền tảng; giới hạn này được nêu để không đánh đồng kiểm chứng Linux với chạy trên mọi máy.

## Dashboard bổ sung

Chạy riêng `npm run test:dashboard` theo năm yêu cầu tại SRS3.8.1 trong góp ý. Các mã TC-DASH là định danh nội bộ cho nhóm bổ sung, **không thuộc82 mã PDF**. Không kiểm tra “đúng6 thẻ”. **Kết quả: 5 ca, 4 Pass / 1 Fail / 0 Pending / 0 Skipped**; Fail ở thẻ Số xe bị thiếu. Bằng chứng được lưu riêng tại `verification/2026-11-11/dashboard-results.*`.

## 12/12/2026 · Kiểm thử hàm trên test 0119639

Chạy từ thư mục tests bằng `node scripts/check-tests.js --unit ../backend/server.js`. Nạp nguyên định nghĩa của ba hàm và HttpError từ mã nguồn. Giả lập jwt.verify, req, res và next. Không khởi động máy chủ. Dòng kiểm tra JavaScript chỉ là kiểm tra tĩnh. Chưa chạy lại Cypress sau khi sửa.

```text
Kiểm tra đạt: 21 file JavaScript; đúng 82 mã PDF (77 API + 5 UI), không thiếu/trùng; 5 ca dashboard riêng.
2026-12-12T09:03:10.234Z v24.24.0 server.js SHA256 d33fc466773bffd7192381455c30b23ac36e72a51f8a5d69ed747da5d34184ab
UT-AUTH-01 PASS
UT-AUTH-02 PASS
UT-AUTH-03 PASS
UT-AUTH-04 PASS
UT-ROLE-01 PASS
UT-ROLE-02 PASS
UT-QTY-01 PASS
UT-QTY-02 PASS
UT-QTY-03 PASS
UT-QTY-04 PASS
UT-QTY-05 PASS
UT-QTY-06 PASS
UT-QTY-07 PASS
UT-QTY-08 PASS
UT-QTY-09 PASS
UT-QTY-10 PASS
UT-QTY-11 PASS
Unit: 17 PASS, 0 FAIL
```
