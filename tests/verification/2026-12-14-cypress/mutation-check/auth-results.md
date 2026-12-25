# Kết quả Cypress

2026-12-14T10:41:28.360Z

Commit: unknown

Tổng 20; Pass 18; Fail 2; Pending 0; Skipped 0.

| Spec | Test | Kết quả | Lỗi |
|---|---|---|---|
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-01 – Đăng nhập thành công với tài khoản Quản lý | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-02 – Sai mật khẩu | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-03 – Tên đăng nhập không tồn tại, thông báo không lộ thông tin | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-04 – Thiếu username | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-05 – Thiếu password | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-06 – Username khác chữ hoa/thường | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-07 – Mật khẩu được lưu dạng băm bcrypt | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-08 – Gọi API không có header Authorization | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-09 – Token sai định dạng | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-10 – Header thiếu tiền tố Bearer | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-11 – Thời hạn token đúng 12 giờ theo SRS | failed | AssertionError: exp − iat (giây): expected 28800 to equal 43200     at Context.eval (webpack://autogara-tests/./cypress/e2e/api/auth.cy.js:91:65) |
| cypress/e2e/api/auth.cy.js | F01 – Xác thực (API) > TC-AUTH-12 – Token đã hết hạn bị từ chối | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Phân quyền (API, bảng quyết định) > TC-AUTH-13 – Quy tắc R1: Lễ tân thêm nhân viên | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Phân quyền (API, bảng quyết định) > TC-AUTH-14 – Quy tắc R2: Quản lý thêm nhân viên | failed | AssertionError: expected '$2a$08$Vs0KQeY6q9zpTMbQZplnM.WZpI6zExNr5AOIYuaH/04w8smqH1Fs2' to match /^\$2[ab]\$10\$/     at Context.eval (webpack://autogara-tests/./cypress/e2e/api/auth.cy.js:129:38) |
| cypress/e2e/api/auth.cy.js | F01 – Phân quyền (API, bảng quyết định) > TC-AUTH-15 – Quy tắc R3: Lễ tân thêm dịch vụ | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Phân quyền (API, bảng quyết định) > TC-AUTH-16 – Quy tắc R4: Lễ tân thêm phụ tùng vào kho | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Phân quyền (API, bảng quyết định) > TC-AUTH-17 – Quy tắc R5: Lễ tân nhập kho | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Phân quyền (API, bảng quyết định) > TC-AUTH-18 – Quy tắc R6: Lễ tân xem danh sách nhân viên | passed |  |
| cypress/e2e/api/auth.cy.js | F01 – Phân quyền (API, bảng quyết định) > TC-AUTH-19 – Quản lý tự xoá tài khoản của mình | passed |  |
| cypress/e2e/ui/login.cy.js | F01 – Đăng nhập (E2E) > TC-AUTH-20 – Đăng nhập qua giao diện | passed |  |
