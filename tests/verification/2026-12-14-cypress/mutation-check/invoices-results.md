# Kết quả Cypress

2026-12-14T10:42:08.447Z

Commit: unknown

Tổng 18; Pass 16; Fail 2; Pending 0; Skipped 0.

| Spec | Test | Kết quả | Lỗi |
|---|---|---|---|
| cypress/e2e/ui/invoices.cy.js | P1 – Hóa đơn (giao diện và backend thật) > TC-INV-12 – Giao diện có đủ Tiền mặt, Chuyển khoản và Thẻ | failed | AssertionError: Timed out retrying after 6000ms: đủ ba phương thức theo SRS: expected '[ <option>, 1 more... ]' to have a length at least 3 but got 2     at Context.eval (webpack://autogara-tests/./cypress/e2e/ui/invoices.cy.js:29:70) |
| cypress/e2e/ui/invoices.cy.js | P1 – Hóa đơn (giao diện và backend thật) > TC-INV-17 – Giảm 100000 qua giao diện, thu 400000 và hiện Đã thanh toán | failed | AssertionError: Timed out retrying after 6000ms: expected '1200000' to equal '200000'     at Context.eval (webpack://autogara-tests/./cypress/e2e/ui/invoices.cy.js:37:104) |
| cypress/e2e/ui/invoices.cy.js | P1 – Hóa đơn (giao diện và backend thật) > TC-INV-18 – Chỉ phiếu Hoàn thành mới có nút Lập hóa đơn | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-01 – Lập hóa đơn chuẩn cho O2, tổng 500000 | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-02 – Giảm 100000 và chuyển khoản, tổng 400000 | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-03 – Giảm đúng tổng tiền 500000, hóa đơn bằng 0 | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-04 – Giảm giá vượt tổng tiền một đồng bị từ chối | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-05 – Giảm giá âm -50000 bị từ chối | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-06 – Giảm giá không phải số bị từ chối | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-07 – Phiếu O1 chưa hoàn thành không được lập hóa đơn | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-08 – Phiếu O4 đã hủy không được lập hóa đơn | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-09 – Không được lập hóa đơn lần hai cho O3 | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-10 – Giữ nguyên hóa đơn và trạng thái O3 khi lập trùng | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-11 – Phương thức thanh toán bitcoin bị từ chối | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-13 – Phiếu không tồn tại trả 404 | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-14 – Body rỗng thiếu repair_order_id trả 400 | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-15 – Hóa đơn đã lập giữ nguyên giá sau khi đổi giá S1 | passed |  |
| cypress/e2e/api/invoices.cy.js | P1 – Hóa đơn và thanh toán (API thật) > TC-INV-16 – Xem hóa đơn không tồn tại trả 404 | passed |  |
