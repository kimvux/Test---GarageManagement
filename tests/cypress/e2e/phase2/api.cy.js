// Mỗi ca dùng bộ dữ liệu mới trên autogara_test.
describe('Giai đoạn 2 – API', () => {
  beforeEach(() => { cy.task('db:seed'); });

  it('TC-GD-01 – Đang sửa → Tiếp nhận', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/5/status', {"status": "tiep_nhan"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=5"}).then(rows => expect(rows[0].v).to.deep.equal("dang_sua"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-02 – Đang sửa → Đã thanh toán', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/5/status', {"status": "da_thanh_toan"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=5"}).then(rows => expect(rows[0].v).to.deep.equal("dang_sua"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-03 – Hoàn thành → Tiếp nhận', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/2/status', {"status": "tiep_nhan"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=2"}).then(rows => expect(rows[0].v).to.deep.equal("hoan_thanh"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-04 – Hoàn thành → Đang sửa', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/2/status', {"status": "dang_sua"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=2"}).then(rows => expect(rows[0].v).to.deep.equal("hoan_thanh"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-05 – Hoàn thành → Hủy', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/2/status', {"status": "huy"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=2"}).then(rows => expect(rows[0].v).to.deep.equal("hoan_thanh"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-06 – Đã thanh toán → Đang sửa', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/3/status', {"status": "dang_sua"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=3"}).then(rows => expect(rows[0].v).to.deep.equal("da_thanh_toan"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-07 – Đã thanh toán → Hoàn thành', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/3/status', {"status": "hoan_thanh"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=3"}).then(rows => expect(rows[0].v).to.deep.equal("da_thanh_toan"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-08 – Đã thanh toán → Hủy', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/3/status', {"status": "huy"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=3"}).then(rows => expect(rows[0].v).to.deep.equal("da_thanh_toan"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-09 – Hủy → Tiếp nhận', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/4/status', {"status": "tiep_nhan"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=4"}).then(rows => expect(rows[0].v).to.deep.equal("huy"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-10 – Hủy → Hoàn thành', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('PUT', '/api/repair-orders/4/status', {"status": "hoan_thanh"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=4"}).then(rows => expect(rows[0].v).to.deep.equal("huy"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-11 – Thêm dịch vụ khi đã hủy', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/repair-orders/4/services', {"service_id": 1, "qty": 1}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=4"}).then(rows => expect(rows[0].v).to.deep.equal("huy"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-12 – Xóa dịch vụ khi đã hủy', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('DELETE', '/api/repair-orders/4/services/1', null, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=4"}).then(rows => expect(rows[0].v).to.deep.equal("huy"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-13 – Xóa phụ tùng khi đã hủy', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('DELETE', '/api/repair-orders/4/parts/1', null, token).then(res => {
        cy.task('db:query', {sql: "SELECT status AS v FROM repair_orders WHERE id=4"}).then(rows => expect(rows[0].v).to.deep.equal("huy"));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-14 – Số lượng dịch vụ bằng 0', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/repair-orders/1/services', {"service_id": 1, "qty": 0}, token).then(res => {
        cy.task('db:query', {sql: "SELECT count(*)::int v FROM order_services WHERE order_id=1"}).then(rows => expect(rows[0].v).to.deep.equal(0));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-15 – Xóa nhân viên vừa tạo', () => {
    cy.apiLogin('quan_ly').then(token => {
      cy.api('POST','/api/users',{username:'gd3',password:'Test123!',full_name:'Test GD'},token).then(r=>expect(r.body.id).to.eq(3));
      cy.api('DELETE', '/api/users/3', null, token).then(res => {
        cy.task('db:query', {sql: "SELECT count(*)::int v FROM users WHERE id=3"}).then(rows => expect(rows[0].v).to.deep.equal(0));
        
        expect(res.status).to.eq(200);
      });
    });
  });

  it('TC-GD-16 – Bỏ trống phương thức', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/invoices', {"repair_order_id": 2}, token).then(res => {
        cy.task('db:query', {sql: "SELECT payment_method AS v FROM invoices WHERE repair_order_id=2"}).then(rows => expect(rows[0].v).to.deep.equal("tien_mat"));
        
        expect(res.status).to.eq(200);
      });
    });
  });

  it('TC-GD-17 – Tạo khách hàng', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/customers', {"name": "Khách GD", "phone": "0900000003"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT phone v FROM customers WHERE id=3"}).then(rows => expect(rows[0].v).to.deep.equal("0900000003"));
        
        expect(res.status).to.eq(200);
      });
    });
  });

  it('TC-GD-18 – Khách thiếu SĐT', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/customers', {"name": "Khách GD"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT count(*)::int v FROM customers"}).then(rows => expect(rows[0].v).to.deep.equal(2));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-19 – Xe trùng biển số', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/vehicles', {"customer_id": 1, "brand": "Kia", "model": "K3", "plate": "51A-123.45"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT count(*)::int v FROM vehicles"}).then(rows => expect(rows[0].v).to.deep.equal(2));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-20 – Tắt dịch vụ bằng API', () => {
    cy.apiLogin('quan_ly').then(token => {
      
      cy.api('PUT', '/api/services/1', {"name": "Thay dầu", "price": 200000, "active": false}, token).then(res => {
        cy.task('db:query', {sql: "SELECT active v FROM services WHERE id=1"}).then(rows => expect(rows[0].v).to.deep.equal(false));
        
        expect(res.status).to.eq(200);
      });
    });
  });

  it('TC-GD-21 – Lễ tân không được xóa', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('DELETE', '/api/services/3', null, token).then(res => {
        cy.task('db:query', {sql: "SELECT count(*)::int v FROM services WHERE id=3"}).then(rows => expect(rows[0].v).to.deep.equal(1));
        
        expect(res.status).to.eq(403);
      });
    });
  });

  it('TC-GD-22 – Ngày hẹn sai định dạng', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/appointments', {"customer_id": 1, "scheduled_at": "abc"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT count(*)::int v FROM appointments"}).then(rows => expect(rows[0].v).to.deep.equal(0));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-23 – Hẹn xe của khách khác', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/appointments', {"customer_id": 1, "vehicle_id": 2, "scheduled_at": "2030-01-15T09:30"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT count(*)::int v FROM appointments"}).then(rows => expect(rows[0].v).to.deep.equal(0));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-24 – Tạo lịch chờ xác nhận', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/appointments', {"customer_id": 1, "vehicle_id": 1, "scheduled_at": "2030-01-15T09:30"}, token).then(res => {
        cy.task('db:query', {sql: "SELECT status v FROM appointments WHERE id=1"}).then(rows => expect(rows[0].v).to.deep.equal("cho_xac_nhan"));
        
        expect(res.status).to.eq(200);
      });
    });
  });

  it('TC-GD-25 – Đếm khách và xe', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('GET', '/api/reports/dashboard', null, token).then(res => {
        
        expect(res.body).to.include({totalCustomers:2,totalVehicles:2});
        expect(res.status).to.eq(200);
      });
    });
  });

  it('TC-GD-26 – Chặn lễ tân xem doanh thu', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('GET', '/api/reports/revenue?period=year', null, token).then(res => {
        
        
        expect(res.status).to.eq(403);
      });
    });
  });

  it('TC-GD-27 – Doanh thu năm của quản lý', () => {
    cy.apiLogin('quan_ly').then(token => {
      
      cy.api('GET', '/api/reports/revenue?period=year', null, token).then(res => {
        
        expect(res.body.reduce((n,r)=>n+Number(r.revenue),0)).to.eq(50000);
        expect(res.status).to.eq(200);
      });
    });
  });

  it('TC-GD-28 – Thiếu mã phụ tùng', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/repair-orders/1/parts', {"qty": 1}, token).then(res => {
        cy.task('db:query', {sql: "SELECT count(*)::int v FROM order_parts WHERE order_id=1"}).then(rows => expect(rows[0].v).to.deep.equal(0));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-29 – Phiếu hủy không trừ kho', () => {
    cy.apiLogin('nhan_vien_le_tan').then(token => {
      
      cy.api('POST', '/api/repair-orders/4/parts', {"part_id": 1, "qty": 1}, token).then(res => {
        cy.task('db:query', {sql: "SELECT stock_qty v FROM parts WHERE id=1"}).then(rows => expect(rows[0].v).to.deep.equal(10));
        
        expect(res.status).to.eq(400);
      });
    });
  });

  it('TC-GD-30 – Ngưỡng nhập bằng 3', () => {
    cy.apiLogin('quan_ly').then(token => {
      
      cy.api('POST', '/api/parts', {"name": "Ốc", "price": 500, "min_stock": 3}, token).then(res => {
        cy.task('db:query', {sql: "SELECT min_stock v FROM parts WHERE id=5"}).then(rows => expect(rows[0].v).to.deep.equal(3));
        
        expect(res.status).to.eq(200);
      });
    });
  });
});
