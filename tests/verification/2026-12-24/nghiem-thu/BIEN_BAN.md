# Biên bản nghiệm thu F01–F08 – 24/12/2026

Ứng với sheet Test Spec, dòng 79–86 của Test Specification.xlsx.

| Mục | Giá trị |
|---|---|
| Người chạy | Nguyễn Lương, 24/12/2026 |
| Người xác nhận chéo | **Chưa có** |
| Bản được thử | Nhánh `test`, commit `0119639`, chạy cục bộ: backend `localhost:3000`, giao diện `localhost:5500` |
| Dữ liệu | Dữ liệu seed của bộ test, nạp lại trước mỗi mục. Không dùng dữ liệu demo, không gọi Render hay Neon |
| Trình duyệt | Chromium, khổ 1366 × 768; riêng F08 thêm khổ 390 × 844 |

**Cách thực hiện.** Các bước được bấm trên giao diện thật qua Chromium do kịch bản `nghiemthu.py` điều khiển từng thao tác (đăng nhập, mở trang, điền form, bấm nút), mỗi bước có ảnh chụp và đối chiếu với CSDL. Kết luận Đạt hay Không đạt do người chạy đọc từ ảnh và số liệu trong `quan-sat.json`, kịch bản không tự chấm. Đây chưa phải một người tự tay bấm chuột; người xác nhận chéo nên bấm lại bằng tay trên trình duyệt thường.

**Khác với tiêu đề bảng.** Sheet ghi "trên bản staging". Bản đang triển khai trên Render là nhánh `main` (31da31c) với dữ liệu thật, khác bản được kiểm thử, nên lượt này chạy cục bộ.

| Mục | Tiêu chí | Kết quả | Quan sát | Mã lỗi | Ảnh |
|---|---|---|---|---|---|
| F01 | Đăng nhập 2 vai trò. Lễ tân không xem được doanh thu. | **Không đạt** | Hai tài khoản đăng nhập được, đúng tên và vai trò. Lễ tân không có menu Báo cáo và Nhân viên. Nhưng Dashboard của lễ tân vẫn hiện "Doanh thu hôm nay 50.000 đ", "Doanh thu tháng này 50.000 đ" và biểu đồ doanh thu; gọi thẳng `/api/reports/revenue` trả 200 kèm số tiền. | M02_TC27 | `F01-1` … `F01-4` |
| F02 | Tra biển số và đối chiếu lịch sử phiếu của xe. | **Không đạt** | Trang Xe tìm 51A-123.45 ra đúng một dòng (Toyota Vios, Nguyễn Văn A) nhưng không có lịch sử phiếu; bấm vào dòng không mở gì. Phải sang trang Phiếu sửa chữa tìm cùng biển mới thấy PS0001 và PS0002, khớp CSDL. | KH10 | `F02-1` … `F02-3` |
| F03 | Tạo và hoàn tất phiếu. Kiểm tra tổng khi thêm dịch vụ. | **Đạt** | Tạo PS0006 (Tiếp nhận, 0 đ) → Đang sửa → thêm Thay dầu × 1: tổng 200.000 đ → thêm Rửa xe × 2: tổng 300.000 đ → Hoàn thành; nút Thêm dịch vụ biến mất. Tổng trên màn hình khớp CSDL ở mọi bước. | – | `F03-1` … `F03-3` |
| F04 | Quản lý tạm ngưng rồi bật dịch vụ. Lịch sử còn nguyên. | **Không đạt** | Form Sửa dịch vụ chỉ có tên, mô tả, giá, thời gian; không có điều khiển trạng thái, danh sách chỉ có nút sửa và xóa. Quản lý không tạm ngưng được Rửa xe trên giao diện. Mở rồi bấm Lưu dịch vụ Sơn dặm đang tạm ngưng thì nó tự chuyển thành Hoạt động (form luôn gửi `active: true`). Đối chứng: tắt bằng API thì được, dòng dịch vụ của PS0003 còn nguyên. | DV05 / DV06 | `F04-1` … `F04-4` |
| F05 | Thêm phụ tùng rồi hủy phiếu. Tồn kho về số cũ. | **Đạt** | Lọc dầu tồn 10 → thêm × 2 vào PS0001: tồn 8, tổng phiếu 300.000 đ → hủy phiếu: tồn về 10. | – | `F05-1` … `F05-3` |
| F06 | Tạo hai lịch cùng xe, cùng giờ. Chỉ lưu một lịch. | **Không đạt** | Tạo hai lịch cho xe 51A-123.45 lúc 09:30 ngày 25/12/2026. Cả hai lần đều báo "Đặt lịch thành công"; CSDL có 2 lịch trùng xe, trùng giờ. | M01_TC24 | `F06-1`, `F06-2` |
| F07 | Thu tiền một lần. Đối chiếu giá và trạng thái đã trả. | **Đạt** | PS0002: dịch vụ 200.000 đ + phụ tùng 2 × 150.000 đ = 500.000 đ, khớp form hóa đơn. Thu tiền mặt → HĐ0002 500.000 đ, phiếu Đã thanh toán, mất nút Lập hóa đơn và ô đổi trạng thái. Đối chứng: gọi API thu lần hai trả 400 "Phiếu đã được thanh toán", vẫn chỉ có 1 hóa đơn. | – | `F07-1` … `F07-5` |
| F08 | Đối chiếu số xe và doanh thu. Kiểm tra trên khổ 390 px. | **Không đạt** | Doanh thu khớp: Dashboard và Báo cáo năm đều 50.000 đ, bằng tổng hóa đơn trong CSDL. Dashboard có 6 thẻ nhưng không có thẻ Số xe (CSDL có 2 xe). Ở khổ 390 px, ô năm bắt đầu tại x ≈ 460 và nút Tải tại x ≈ 598, nằm ngoài màn hình, phải cuộn ngang. | BUG-DASH-001, HT14 | `F08-1` … `F08-4` |

Tổng: 3 đạt, 5 không đạt. Cả 5 mục không đạt đều rơi vào lỗi đã có mã; không phát sinh mã lỗi mới.

**Quan sát thêm ở F04.** Việc lưu form làm dịch vụ đang tạm ngưng tự bật lại là một biểu hiện khác của cùng nguyên nhân DV05/DV06 (form không có và không giữ trạng thái). Đề nghị nhóm bổ sung vào mô tả DV05/DV06 trong System Test Defect Log khi xác nhận chéo.

Ảnh nằm trong thư mục `anh/`. Số liệu từng bước nằm trong `quan-sat.json`.
