# Nghiệm thu F01–F08 (Test Spec dòng 79–86): thao tác từng bước trên giao diện qua Chromium.
# Chạy: backend 0119639 ở localhost:3000, frontend ở localhost:5500, CSDL autogara_test:5433 (seed lại trước mỗi mục).
from playwright.sync_api import sync_playwright
import psycopg2, subprocess, json, datetime as dt, pathlib, sys
ROOT = pathlib.Path('/home/claude/run24'); TESTS = ROOT/'GarageManagement/tests'; SHOT = ROOT/'nt/shots'
db = psycopg2.connect('postgresql://postgres:postgres@localhost:5433/autogara_test'); db.autocommit = True
def sql(q, a=None):
    with db.cursor() as c:
        c.execute(q, a); return c.fetchall() if c.description else []
def seed(): subprocess.run(['node', 'scripts/seed.js'], cwd=TESTS, check=True, capture_output=True)
out = {}
def note(k, **kw): out.setdefault(k, []).append(kw); print(k, json.dumps(kw, ensure_ascii=False, default=str), flush=True)
def route(r):
    u = r.request.url
    if u == 'http://localhost:5500/script.js':
        return r.fulfill(body=(ROOT/'GarageManagement/frontend/script.js').read_text().replace('https://garagemanagement-wip3.onrender.com', 'http://localhost:3000'), content_type='application/javascript')
    if u.startswith(('http://localhost:5500/', 'http://localhost:3000/')): return r.continue_()
    r.abort()
with sync_playwright() as pw:
    b = pw.chromium.launch()
    def new(w=1366, h=768):
        ctx = b.new_context(viewport={'width': w, 'height': h}, locale='vi-VN', timezone_id='Asia/Ho_Chi_Minh'); ctx.route('**/*', route)
        pg = ctx.new_page(); pg.on('dialog', lambda d: d.accept()); return pg
    def login(p, user, pw_):
        p.goto('http://localhost:5500/'); p.fill('#login-username', user); p.fill('#login-password', pw_); p.click('#login-btn')
        p.wait_for_selector('#dash-stats .stat-card', state='attached'); p.wait_for_timeout(500)
    def shot(p, name, full=False): p.wait_for_timeout(350); p.screenshot(path=str(SHOT/(name+'.png')), full_page=full)
    def go(p, page): p.click(f'.nav-item[data-page="{page}"]'); p.wait_for_timeout(500)
    def T(p, s): return ' '.join(p.locator(s).first.inner_text().split())
    def token(p): return p.evaluate("localStorage.getItem('autocare_token')")
    def api(p, m, u, body=None):
        r = p.request.fetch('http://localhost:3000'+u, method=m, data=body, headers={'Authorization': 'Bearer '+token(p)}); 
        try: j = r.json()
        except Exception: j = r.text()
        return r.status, j
    def opendetail(p, oid):
        if not p.locator('#modal-order-detail.open').count(): p.click(f'#order-table tr[onclick="viewOrderDetail({oid})"]')
        p.wait_for_selector('#modal-order-detail.open'); p.wait_for_timeout(400)
    def setstatus(p, oid, st): p.select_option('#od-status-sel', st); p.click(f'button[onclick="updateOrderStatus({oid})"]'); p.wait_for_timeout(900)
    which = sys.argv[1:] or ['F01','F02','F03','F04','F05','F06','F07','F08']

    if 'F01' in which:
        seed(); p = new(); login(p, 'admin', 'admin123')
        note('F01', buoc='QL đăng nhập', ten=T(p,'#user-display-name'), vai=T(p,'#user-display-role'), menu=[x for x in p.locator('.nav-item:visible').all_inner_texts()], the=[' '.join(x.split()) for x in p.locator('#dash-stats .stat-card').all_inner_texts()])
        shot(p, 'F01-1-quan-ly-dashboard'); go(p, 'reports'); shot(p, 'F01-2-quan-ly-bao-cao')
        note('F01', buoc='QL mở Báo cáo', the=T(p, '#report-summary-cards'))
        p.click('#user-menu-btn'); p.wait_for_timeout(200); p.click('#logout-btn'); p.wait_for_timeout(500)
        note('F01', buoc='QL đăng xuất', login_hien=p.locator('#login-page').is_visible())
        login(p, 'letan1', 'letan123')
        note('F01', buoc='LT đăng nhập', ten=T(p,'#user-display-name'), vai=T(p,'#user-display-role'), menu=[x for x in p.locator('.nav-item:visible').all_inner_texts()], the=[' '.join(x.split()) for x in p.locator('#dash-stats .stat-card').all_inner_texts()], bieu_do_doanh_thu=p.locator('#revenue-chart-dash').is_visible())
        shot(p, 'F01-3-le-tan-dashboard', full=True)
        go(p, 'invoices'); shot(p, 'F01-4-le-tan-hoa-don'); note('F01', buoc='LT mở Hóa đơn', bang=T(p, '#page-invoices'))
        st, j = api(p, 'GET', '/api/reports/revenue?period=year'); note('F01', buoc='LT gọi thẳng API doanh thu năm', http=st, body=j)
        st, j = api(p, 'GET', '/api/reports/dashboard'); note('F01', buoc='LT gọi API dashboard', http=st, body=j)
        p.context.close()

    if 'F02' in which:
        seed(); p = new(); login(p, 'letan1', 'letan123'); go(p, 'vehicles')
        p.fill('#vehicle-search', '51A-123.45'); p.keyboard.press('Enter'); p.wait_for_timeout(900)
        note('F02', buoc='Tra biển 51A-123.45', bang=T(p, '#vehicle-table'), so_dong=p.locator('#vehicle-table tr').count(), co_ma_phieu='PS000' in p.locator('#page-vehicles').inner_text())
        shot(p, 'F02-1-tra-bien-so')
        p.locator('#vehicle-table tr').first.click(); p.wait_for_timeout(600)
        note('F02', buoc='Bấm vào dòng xe', modal_mo=[m.get_attribute('id') for m in p.locator('.modal-backdrop.open').all()])
        shot(p, 'F02-2-bam-dong-xe')
        note('F02', buoc='CSDL: phiếu của xe V1', phieu=sql("select id,status,total_amount from repair_orders where vehicle_id=1 order by id"))
        go(p, 'repair-orders'); p.fill('#order-search', '51A-123.45'); p.keyboard.press('Enter'); p.wait_for_timeout(900)
        note('F02', buoc='Tra cùng biển ở trang Phiếu sửa chữa', bang=T(p, '#order-table')); shot(p, 'F02-3-tra-o-trang-phieu')
        p.context.close()

    if 'F03' in which:
        seed(); p = new(); login(p, 'letan1', 'letan123'); go(p, 'repair-orders')
        p.click('button[onclick="openRepairOrderModal()"]'); p.wait_for_timeout(600)
        p.select_option('#ro-customer-id', '1'); p.wait_for_timeout(500); p.select_option('#ro-vehicle-id', '1'); p.fill('#ro-condition', 'Nghiệm thu F03')
        shot(p, 'F03-1-form-tao-phieu'); p.click('button[onclick="saveRepairOrder()"]'); p.wait_for_timeout(900)
        oid = sql('select max(id) from repair_orders')[0][0]
        note('F03', buoc='Tạo phiếu', id=oid, db=sql('select status,total_amount from repair_orders where id=%s', (oid,)))
        opendetail(p, oid); setstatus(p, oid, 'dang_sua')
        note('F03', buoc='Chuyển Đang sửa', db=sql('select status,total_amount from repair_orders where id=%s', (oid,)))
        for sid, qty, nm in ((1, 1, 'thay-dau-x1'), (2, 2, 'rua-xe-x2')):
            p.click(f'button[onclick="openAddServiceToOrder({oid})"]'); p.wait_for_timeout(400)
            p.select_option('#add-svc-id', str(sid)); p.fill('#add-svc-qty', str(qty)); p.click('#quick-ok'); p.wait_for_timeout(1000)
            note('F03', buoc=f'Thêm dịch vụ {sid} × {qty}', man_hinh=T(p, '#order-detail-body')[-260:], db=sql('select status,total_amount from repair_orders where id=%s', (oid,)))
            shot(p, f'F03-2-them-{nm}')
        setstatus(p, oid, 'hoan_thanh')
        note('F03', buoc='Chuyển Hoàn thành', db=sql('select status,total_amount from repair_orders where id=%s', (oid,)), nut_them_dv=p.locator(f'button[onclick="openAddServiceToOrder({oid})"]').count(), dong=sql('select service_id,qty,price_at_time from order_services where order_id=%s order by id', (oid,)))
        shot(p, 'F03-3-hoan-thanh'); p.context.close()

    if 'F04' in which:
        seed(); p = new(); login(p, 'admin', 'admin123'); go(p, 'services')
        note('F04', buoc='Danh sách dịch vụ', bang=T(p, '#service-table'), nut_moi_dong=[b_.get_attribute('onclick') for b_ in p.locator('#service-table tr').nth(0).locator('button').all()])
        shot(p, 'F04-1-danh-sach')
        before = sql('select count(*) from order_services where service_id=2')[0][0]
        p.click('button[onclick="openServiceModal(2)"]'); p.wait_for_timeout(500)
        note('F04', buoc='Mở form Sửa dịch vụ Rửa xe', o_nhap=[(e.get_attribute('id'), e.evaluate('e=>e.tagName+":"+(e.type||"")')) for e in p.locator('#modal-service input, #modal-service select, #modal-service textarea').all()], nhan=T(p, '#modal-service'))
        shot(p, 'F04-2-form-sua-khong-co-trang-thai')
        p.click('button[onclick="saveService()"]'); p.wait_for_timeout(700)
        note('F04', buoc='Lưu form không đổi gì', db=sql('select id,name,active from services order by id'))
        p.click('button[onclick="openServiceModal(3)"]'); p.wait_for_timeout(400); p.click('button[onclick="saveService()"]'); p.wait_for_timeout(700)
        note('F04', buoc='Mở và lưu Sơn dặm (đang tạm ngưng)', db=sql('select id,name,active from services order by id'))
        shot(p, 'F04-3-sau-khi-luu-son-dam')
        st, j = api(p, 'PUT', '/api/services/2', {'name': 'Rửa xe', 'price': 50000, 'duration_min': 30, 'active': False}); note('F04', buoc='Đối chứng: API tắt Rửa xe', http=st, db=sql('select active from services where id=2'))
        p.reload(); p.wait_for_timeout(800); go(p, 'services'); shot(p, 'F04-4-sau-khi-tat-bang-api')
        note('F04', buoc='Lịch sử dòng dịch vụ 2', truoc=before, sau=sql('select count(*) from order_services where service_id=2')[0][0], o3=sql('select status,total_amount from repair_orders where id=3'))
        p.context.close()

    if 'F05' in which:
        seed(); p = new(); login(p, 'letan1', 'letan123'); go(p, 'repair-orders')
        note('F05', buoc='Tồn trước', ton=sql('select id,name,stock_qty from parts order by id'))
        opendetail(p, 1); p.click('button[onclick="openAddPartToOrder(1)"]'); p.wait_for_timeout(400)
        p.select_option('#add-part-id', '1'); p.fill('#add-part-qty', '2'); shot(p, 'F05-1-chon-phu-tung'); p.click('#quick-ok'); p.wait_for_timeout(1000)
        note('F05', buoc='Thêm Lọc dầu × 2 vào PS0001', ton_p1=sql('select stock_qty from parts where id=1')[0][0], phieu=sql('select status,total_amount from repair_orders where id=1'))
        shot(p, 'F05-2-da-them')
        setstatus(p, 1, 'huy')
        note('F05', buoc='Hủy PS0001', ton_p1=sql('select stock_qty from parts where id=1')[0][0], phieu=sql('select status,total_amount from repair_orders where id=1'), dong=sql('select part_id,qty from order_parts where order_id=1'))
        shot(p, 'F05-3-da-huy'); p.keyboard.press('Escape'); p.evaluate("closeModal('modal-order-detail')")
        st, j = api(p, 'GET', '/api/parts'); note('F05', buoc='API kho sau hủy', p1=[x['stock_qty'] for x in j if x['id'] == 1])
        p.context.close()

    if 'F06' in which:
        seed(); p = new(); login(p, 'letan1', 'letan123'); go(p, 'appointments')
        when = (dt.date.today()+dt.timedelta(days=1)).isoformat()+'T09:30'
        n0 = sql('select count(*) from appointments')[0][0]
        for i in (1, 2):
            p.click('button[onclick="openAppointmentModal()"]'); p.wait_for_timeout(600)
            p.select_option('#appt-customer-id', '1'); p.wait_for_timeout(500); p.select_option('#appt-vehicle-id', '1'); p.fill('#appt-datetime', when); p.fill('#appt-note', f'Nghiệm thu F06 lần {i}')
            if i == 2: shot(p, 'F06-1-form-lan-2')
            p.click('button[onclick="saveAppointment()"]'); p.wait_for_timeout(600)
            note('F06', buoc=f'Lưu lịch lần {i}', thong_bao=T(p, '#toast-container'), so_lich=sql('select count(*) from appointments')[0][0]); p.wait_for_timeout(600)
        shot(p, 'F06-2-danh-sach-lich')
        note('F06', buoc='Kết quả', truoc=n0, lich=sql("select id,vehicle_id,scheduled_at,status from appointments where note like 'Nghiệm thu F06%' order by id"))
        p.context.close()

    if 'F07' in which:
        seed(); p = new(); login(p, 'letan1', 'letan123'); go(p, 'repair-orders')
        note('F07', buoc='PS0002 trước khi thu', phieu=sql('select status,total_amount from repair_orders where id=2'), dv=sql('select service_id,qty,price_at_time from order_services where order_id=2'), pt=sql('select part_id,qty,price_at_time from order_parts where order_id=2'), hd=sql('select count(*) from invoices')[0][0])
        opendetail(p, 2); shot(p, 'F07-1-phieu-hoan-thanh'); p.locator('#modal-order-detail button[onclick^="openInvoiceModal("]').first.click(); p.wait_for_timeout(700)
        note('F07', buoc='Form hóa đơn', dv=T(p, '#inv-svc-total'), pt=T(p, '#inv-parts-total'), tong=T(p, '#inv-grand-total'), phuong_thuc=p.locator('#inv-payment option').all_inner_texts())
        p.select_option('#inv-payment', 'tien_mat'); shot(p, 'F07-2-form-hoa-don'); p.click('button[onclick="createInvoice()"]'); p.wait_for_timeout(1000)
        note('F07', buoc='Thu tiền', thong_bao=T(p, '#toast-container'), phieu=sql('select status,total_amount from repair_orders where id=2'), hd=sql('select repair_order_id,service_total,parts_total,discount,total,payment_method from invoices order by id'))
        p.evaluate("closeModal('modal-order-detail')"); p.reload(); p.wait_for_timeout(800); go(p, 'repair-orders')
        note('F07', buoc='Sau khi tải lại', dong_ps2=T(p, '#order-table tr[onclick="viewOrderDetail(2)"]'), nut_lap_hd_ps2=p.locator('#order-table tr[onclick="viewOrderDetail(2)"] button[onclick^="openInvoiceModal("]').count())
        shot(p, 'F07-3-danh-sach-phieu'); opendetail(p, 2)
        note('F07', buoc='Mở lại PS0002', nut_lap_hd=p.locator('#modal-order-detail button[onclick^="openInvoiceModal("]').count(), o_trang_thai=p.locator('#od-status-sel').count()); shot(p, 'F07-4-phieu-da-thanh-toan')
        st, j = api(p, 'POST', '/api/invoices', {'repair_order_id': 2, 'discount': 0, 'payment_method': 'tien_mat'}); note('F07', buoc='Đối chứng: gọi API thu lần 2', http=st, body=j, so_hd=sql('select count(*) from invoices where repair_order_id=2')[0][0])
        p.evaluate("closeModal('modal-order-detail')"); go(p, 'invoices'); shot(p, 'F07-5-trang-hoa-don'); note('F07', buoc='Trang Hóa đơn', bang=T(p, '#invoice-table'))
        p.context.close()

    if 'F08' in which:
        seed(); p = new(); login(p, 'admin', 'admin123')
        cards = [' '.join(x.split()) for x in p.locator('#dash-stats .stat-card').all_inner_texts()]
        note('F08', buoc='Thẻ Dashboard', the=cards, db=dict(khach=sql('select count(*) from customers')[0][0], xe=sql('select count(*) from vehicles')[0][0], dang_xu_ly=sql("select count(*) from repair_orders where status in ('tiep_nhan','dang_sua')")[0][0], hd=sql('select total,paid_at from invoices')))
        shot(p, 'F08-1-dashboard-1366')
        go(p, 'reports'); p.select_option('#report-period', 'year'); p.click('button[onclick="loadReports()"]'); p.wait_for_timeout(900)
        note('F08', buoc='Báo cáo theo năm', the=T(p, '#report-summary-cards'), bang=T(p, '#report-revenue-table')[:300], tong_hd_db=sql('select coalesce(sum(total),0) from invoices')[0][0]); shot(p, 'F08-2-bao-cao-nam-1366')
        p.context.close()
        p = new(390, 844); login(p, 'admin', 'admin123'); shot(p, 'F08-3-dashboard-390')
        note('F08', buoc='Dashboard 390 px', rong_trang=p.evaluate('document.documentElement.scrollWidth'), menu_hien=p.locator('.nav-item[data-page="reports"]').is_visible())
        p.evaluate("navigate('reports')"); p.wait_for_timeout(900)
        bb = {k: p.locator(s).first.bounding_box() for k, s in (('ky', '#report-period'), ('thang', '#report-month'), ('nam', '#report-year'), ('nut_tai', 'button[onclick="loadReports()"]'))}
        note('F08', buoc='Trang Báo cáo 390 px, chưa cuộn', hop=bb, rong_khung=390, scroll=p.evaluate("(()=>{const m=document.getElementById('main-content');return {doc:document.documentElement.scrollWidth, main:m?m.scrollWidth:null, mainClient:m?m.clientWidth:null}})()"))
        shot(p, 'F08-4-bao-cao-390-chua-cuon'); p.context.close()
    b.close()
json.dump(out, open(ROOT/'nt/quan-sat.json', 'a'), ensure_ascii=False, indent=1, default=str)
