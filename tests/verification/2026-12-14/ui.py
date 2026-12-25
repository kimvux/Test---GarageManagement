from playwright.sync_api import sync_playwright
import psycopg2,os,datetime as dt,sys,subprocess,re,json,time,traceback,pathlib
db=psycopg2.connect('postgresql://postgres:postgres@localhost:5433/autogara_test');db.autocommit=True
def sql(q,args=None):
 with db.cursor() as c:
  c.execute(q,args);return c.fetchall() if c.description else []
def one(q):return sql('select '+q)[0][0]
def val(i):return p.locator('#'+i).input_value()
def txt(s):return ' '.join(p.locator(s).inner_text().split())
def wait(ms=180):p.wait_for_timeout(ms)
def click(s):p.locator(s).first.click();wait()
def go(page):click('.nav-item[data-page="'+page+'"]')
def call(a):click('button[onclick^="'+a+'("]:visible')
def fill(i,v):p.fill('#'+i,str(v))
def sel(i,v):p.select_option('#'+i,str(v));wait(90)
def check(ok,*obs):
 details.append(' '.join(map(str,obs)));assert ok,details[-1]
def api(m,u,body=None):
 r=p.request.fetch('http://localhost:3000/api/'+u,method=m,data=body,headers={'Authorization':'Bearer '+token},timeout=5000);trace.append(m+' '+u+' '+str(r.status));return r
def visible(s):return p.locator(s).first.is_visible()
def reload():p.reload();p.wait_for_selector('#dash-stats .stat-card',state='attached');wait()
def toast():return txt('#toast-container')
def login(admin=True,bad=False):
 p.goto('http://localhost:5500/')
 fill('login-username','admin' if admin else 'letan1');fill('login-password','sai' if bad else ('admin123' if admin else 'letan123'));click('#login-btn')
 if not bad:p.wait_for_selector('#dash-stats .stat-card',state='attached')
def layout(ids):
 boxes=[p.locator(s).first.bounding_box()for s in ids]
 check(all(b and b['width']>0 and b['x']>=0 and b['x']+b['width']<=p.viewport_size['width']+1 for b in boxes) and all(a['x']+a['width']<=b['x']+1 or b['x']+b['width']<=a['x']+1 or a['y']+a['height']<=b['y']+1 or b['y']+b['height']<=a['y']+1 for j,a in enumerate(boxes) for b in boxes[j+1:]),str(ids),'không chồng lấn',boxes)
def route(r):
 u=r.request.url
 if u=='http://localhost:5500/script.js':return r.fulfill(body=pathlib.Path('../frontend/script.js').read_text().replace('https://garagemanagement-wip3.onrender.com','http://localhost:3000'),content_type='application/javascript')
 if u.startswith(('http://localhost:5500/','http://localhost:3000/')):return r.continue_()
 r.abort()
def run(k):
 global token
 admin=not(k.startswith(('M01','KH','TC-INV','TC-ORD')) or k in ['DV09','DV10','HT01','HT02','HT07','HT08','HT09','M02_TC07','M02_TC27'])
 login(admin);token=p.evaluate("localStorage.getItem('autocare_token')")
 n=int(k[-2:])
 if k.startswith('M01'):
  tom=(dt.date.today()+dt.timedelta(days=1)).isoformat();day2=(dt.date.today()+dt.timedelta(days=2)).isoformat()
  def add(d=tom,state='cho_xac_nhan'):sql("insert into appointments(customer_id,vehicle_id,scheduled_at,status)values(1,1,%s,%s)",(d+' 09:30',state))
  if n in [24,25,29,30,31,32,28,33,34]:add(tom,{30:'da_xac_nhan',31:'da_xac_nhan',28:'huy',33:'hoan_thanh'}.get(n,'cho_xac_nhan'))
  if n==25:add(day2)
  if n==6:sql('truncate customers cascade');reload()
  go('appointments')
  if n==25:
   fill('appt-date-filter',tom);wait();t=txt('#appt-table');check(p.locator('#appt-table tr').count()==1 and dt.date.fromisoformat(tom).strftime('%d/%m/%Y') in t,t);return
  if n in [29,30,32]:call('confirmAppt' if n==29 else 'cancelAppt')
  if n in [27,28,31,33,34]:
   i=99999 if n==27 else 1;confirm=n in [27,28];r=api('PUT','appointments/'+str(i)+('/confirm' if confirm else '/status'),None if confirm else {'status':'huy' if n==33 else 'hoan_thanh'})
   check(r.ok==(n==31) and (r.ok or 400<=r.status<500),r.status,r.text()[:110])
  if n in [29,30,31,32,27,28,33,34]:
   reload();go('appointments');v=sql('select status from appointments');check(v==([] if n==27 else [({29:'da_xac_nhan',31:'hoan_thanh',33:'hoan_thanh',34:'cho_xac_nhan'}.get(n,'huy'),)]),v,txt('#appt-table'));return
  call('openAppointmentModal')
  if n==26:
   ids=['#appt-customer-id','#appt-vehicle-id','#appt-datetime','#appt-note'];layout(ids+['button[onclick="saveAppointment()"]']);p.focus(ids[0]);seq=[]
   for i in range(25):
    seq.append(p.evaluate('document.activeElement.id'));p.keyboard.press('Tab')
   check(all(x[1:]in seq for x in ids),set(seq));return
  if n!=6:sel('appt-customer-id',1)
  if n in [4,24,35]:sel('appt-vehicle-id',1)
  if n==4:
   sel('appt-customer-id',2);t=txt('#appt-vehicle-id');check(not val('appt-vehicle-id') and '59B' in t and '51A' not in t,t);return
  if n in [17,20]:
   date='2027-04-31' if n==17 else '2027-02-29'
   p.eval_on_selector('#appt-datetime','(e,v)=>e.value=v',date+'T10:00');check(not val('appt-datetime'),'Chrome từ chối',date)
  elif n!=7:fill('appt-datetime','2028-02-29T10:00' if n==19 else tom+('T10:00' if n==35 else 'T09:00' if n==6 else 'T09:30'))
  if n==35:fill('appt-note','Kiểm tra phanh')
  call('saveAppointment');msg=toast();reload();go('appointments')
  if n==19:fill('appt-date-filter','2028-02-29');wait()
  rows=sql('select customer_id,vehicle_id,scheduled_at::text,note,status from appointments')
  t=txt('#appt-table')
  if n in [6,7,17,20]:check(not rows and msg,msg,rows)
  elif n==24:check(len(rows)==1 and 'trùng' in msg.lower(),msg,len(rows),'lịch cùng xe và giờ')
  else:check(len(rows)==1 and rows[0][0]==1 and rows[0][4]=='cho_xac_nhan' and ('2028-02-29' if n==19 else tom) in rows[0][2] and ('10:00' if n in [19,35]else '09:30') in rows[0][2] and (n!=8 or not rows[0][1])and(n!=35 or 'Kiểm tra phanh' in t) and 'Nguyễn Văn A' in t,rows,t)
  return
 if k.startswith('KH'):
  cust=n<=7 or n==15
  if n==13:sql("update vehicles set color='đen' where id=1")
  go('customers' if cust else 'vehicles')
  if n in [4,5,6,10,12]:
   v={4:'Mai An',5:'0912345678',6:'0900000999',10:'51A-123.45',12:'51A-99999'}[n]
   if n==4:sql("update customers set name=case id when 1 then 'Mai An' else 'Lê Bình' end")
   pre='customer' if cust else 'vehicle';fill(pre+'-search',v);wait(350);t=txt('#'+pre+'-table')
   if n==10:check('PS0001' in t and 'PS0002' in t and 'PS0003' not in t,t)
   elif n in [6,12]:check(not t and visible('#'+pre+'-empty'),t,txt('#'+pre+'-empty'))
   else:check(v in t and p.locator('#customer-table tr').count()==1,t)
   return
  if n in [2,13]:
   t='Customer' if cust else 'Vehicle';click('button[onclick="open'+t+'Modal(1)"]');field='customer-address' if cust else 'vehicle-color';v='10 Lê Lợi' if cust else 'Trắng';fill(field,v);call('save'+t);click('button[onclick="open'+t+'Modal(1)"]')
   check(val(field)==v and (val('customer-phone')=='0901234567' and val('customer-name')=='Nguyễn Văn A' if cust else val('vehicle-plate')=='51A-123.45' and val('vehicle-customer-id')=='1'),val(field),txt('#'+t.lower()+'-table'));return
  if cust:
   call('openCustomerModal');fill('customer-name','' if n==15 else 'An' if n==3 else 'Mai An');fill('customer-phone','' if n==7 else '0900000789' if n==15 else '0900000123');call('saveCustomer');msg=toast()
   if n==3:click('button[onclick^="deleteCustomer(3,"]')
   reload();go('customers');fill('customer-search','0900000123');wait(320);t=txt('#customer-table');check(one('count(*) from customers')==(3 if n==1 else 2) and ('Mai An' in t if n==1 else not t) and (n not in [7,15] or msg),msg,t,one('count(*) from customers'));return
  call('openVehicleModal');sel('vehicle-customer-id',2 if n==9 else 1);plate={8:'51a-78901',9:'51A-123.45',11:'',14:'51A-77777'}[n]
  for key,v in zip(['plate','brand','model','color','year'],[plate,'Honda' if n==14 else 'Toyota','City' if n==14 else 'Vios','đen',2020]):fill('vehicle-'+key,v)
  call('saveVehicle');msg=toast()
  if n==14:click('button[onclick^="deleteVehicle(3,"]')
  reload();go('vehicles');t=txt('#vehicle-table');check(one('count(*) from vehicles')==(3 if n==8 else 2) and (plate.upper()in t if n==8 else '51A-77777' not in t) and '51A-123.45' in t and (n not in [9,11] or msg),msg,t);return
 return more(k,n)
def cards():
 return {x.locator('.stat-label').inner_text().strip():re.sub(r'\D','',x.locator('.stat-value').inner_text())for x in p.locator('#dash-stats .stat-card').all()}
def invoices(rows):
 sql('delete from invoices')
 for i,(d,x)in enumerate(rows,1):
  sql("insert into invoices(repair_order_id,total,paid_at) values(%s,%s,%s)",(i,x,d))
def more(k,n):
 if k.startswith('M02'):
  if n in [30,31,32,33,26,19]:
   if n==19:
    invoices([(dt.date.today(),200000),(dt.date.today()-dt.timedelta(days=1),300000)]);reload()
   m=cards();exp={30:('Tổng khách hàng','2'),31:('Phiếu đang xử lý','2'),32:('Doanh thu hôm nay','50000'),33:('Doanh thu tháng này','50000'),26:('Số xe','2'),19:('Doanh thu tháng này','500000')}[n]
   check(m.get(exp[0],m.get('Tổng số xe'))==exp[1] and(n!=19 or m.get('Doanh thu hôm nay')=='200000'),m);return
  if n==7:check(not visible('[data-page=reports]'),'Hiện mục Báo cáo',visible('[data-page=reports]'));return
  if n==27:
   r=api('GET','reports/revenue?period=year');check(r.status==403,r.status,r.text()[:150]);return
  if n==6:
   sql("delete from order_services;delete from services;insert into services(id,name,price) select i,'D'||i,case when i=1 then 900000 else 1000 end from generate_series(1,11)i;insert into repair_orders(id,customer_id,vehicle_id) select i,1,1 from generate_series(6,11)i;insert into order_services(order_id,service_id,qty,price_at_time) select x,s.id,1,s.price from services s cross join lateral generate_series(1,s.id)x")
   go('reports');t=txt('#report-services-list');check(re.findall('D[0-9]+',t)==['D'+str(i)for i in range(11,1,-1)],t);return
  if n==28:
   invoices([('2026-10-'+str(i),100000)for i in [14,15,16]]);go('reports');amount=p.locator('#page-reports input[type=date]').count();check(amount>=2,'Số trường chọn ngày',amount,txt('#report-period'));raise Exception('Chưa xác nhận khoảng ngày')
  if n==25:
   go('reports');sql('alter table invoices rename column paid_at to ag_hidden')
   try:
    size=os.path.getsize(os.getenv('AG_LOG','backend.log'))
    with p.expect_response(lambda r:'/reports/revenue' in r.url)as res:call('loadReports')
    logged=open(os.getenv('AG_LOG','backend.log')).read()[size:]
    check(res.value.status==500 and bool(logged.strip()),'HTTP',res.value.status,'số ký tự log backend mới',len(logged))
   finally:sql('alter table invoices rename column ag_hidden to paid_at')
   return
  go('reports')
  if n==24:
   for mode,field in [('day','month'),('month','year')]:
    sel('report-period',mode);layout(['#report-period','#report-'+field,'button[onclick="loadReports()"]'])
   return
  data={14:('day','2026-10',['2026-10-15','2026-10-15','2026-10-16'],[200,300,100],[('15/10',500,2),('16/10',100,1)]),10:('month','2026',['2025-12-31','2026-01-31','2026-02-01'],[100,200,300],[('01/2026',200,1),('02/2026',300,1)]),18:('year','',['2025-01-01','2025-01-02','2026-01-01'],[200,300,400],[('2025',500,2),('2026',400,1)]),13:('month','2024',[],[],[])}
  for j,last,first in [(20,'2026-11-30','2026-12-01'),(21,'2027-02-28','2027-03-01'),(29,'2028-02-29','2028-03-01')]:data[j]=('day',last[:7],[last,first],[100,200],[(last[-2:]+'/'+last[5:7],100,1)])
  mode,f,days,amounts,exp=data[n]
  if days:invoices([(d,x*1000)for d,x in zip(days,amounts)])
  sel('report-period',mode)
  if f:fill('report-month' if mode=='day' else 'report-year',f)
  call('loadReports');t=txt('#report-revenue-table')
  if not exp:check('Không có dữ liệu' in t and not toast().strip(),t);return
  rows=[r.locator('td').all_inner_texts()for r in p.locator('#report-revenue-table tr').all()]
  check(len(rows)==len(exp) and all(r[0]==d and re.sub(r'\D','',r[1])==str(x*1000)and r[2]==str(c) for r,(d,x,c) in zip(rows,exp)),t)
  if n==14:check(all(str(x)+'.000' in y for x,y in zip([500,100],p.locator('#revenue-chart .chart-bar').evaluate_all('(es)=>es.map(e=>e.title)')))and p.locator('#revenue-chart .chart-bar').count()==2,'Biểu đồ',txt('#revenue-chart'))
  return
 if k.startswith('DV'):
  if n in [9,10]:
   if n==9:r=api('PUT','services/2',{'name':'Rửa xe','price':60000});ok=one('price from services where id=2')==50000
   else:
    adminlogin=p.request.post('http://localhost:3000/api/auth/login',data=dict(username='admin',password='admin123')).json()['token']
    new=p.request.post('http://localhost:3000/api/services',data=dict(name='Rửa gầm',price=80000),headers={'Authorization':'Bearer '+adminlogin}).json()['id']
    r=api('DELETE','services/'+str(new));ok=one('count(*) from services where id='+str(new))==1
   rows=api('GET','services').json();check(r.status==403 and ok and len(rows)==(3 if n==9 else 4),r.status,r.text(),len(rows));return
  go('services')
  if n in [1,3,7,8]:
   call('openServiceModal');fill('service-name',{3:'Rửa gầm',7:''}.get(n,'Vệ sinh kính'));fill('service-price',{3:80000,8:''}.get(n,50000));fill('service-duration',30);fill('service-desc','Lau kính');call('saveService');msg=toast()
   if n==3:click('button[onclick^="deleteService(4,"]')
   reload();go('services');rows=sql('select name,price::int,duration_min,description from services order by id')
   check(len(rows)==(4 if n==1 else 3)and(n!=1 or rows[-1]==('Vệ sinh kính',50000,30,'Lau kính'))and(n not in [7,8] or msg),msg,rows);return
  if n==4:
   click('button[onclick^="deleteService(2,"]');msg=toast();reload();go('services');check('Rửa xe' in txt('#service-table') and one('count(*) from order_services where order_id=3 and service_id=2')==1,msg,txt('#service-table'));return
  i=3 if n==6 else 2
  check(visible(f'button[onclick="openServiceModal({i})"]'),'Có dòng dịch vụ',i,txt('#service-table'))
  click(f'button[onclick="openServiceModal({i})"]')
  if n==2:
   dur=val('service-duration');fill('service-price',60000);call('saveService');click('button[onclick="openServiceModal(2)"]');check(val('service-name')=='Rửa xe'and val('service-price')=='60000'and val('service-duration')==dur,val('service-name'),val('service-price'),dur);return
  check(p.locator('#modal-service input[type=checkbox],#modal-service select,#modal-service [role=switch]').count()>0,'Không có điều khiển bật/tắt trong',txt('#modal-service'));raise Exception('Xác minh thao tác')
 return extra(k,n)
def extra(k,n):
 if k=='TC-AUTH-20':
  check(visible('#page-dashboard')and txt('#user-display-name')=='Quản lý','Đúng mật khẩu',txt('#user-display-name'))
  p.evaluate('localStorage.clear()');login(True,True);check(visible('#login-error')and txt('#login-error') and not visible('#app'),txt('#login-error'));return
 if k=='HT01':
  with p.expect_request(lambda req:'/api/vehicles' in req.url and req.method=='GET')as req:go('vehicles')
  check(bool(token)and req.value.all_headers().get('authorization')=='Bearer '+token,'Đối chiếu Bearer với autocare_token',bool(token));return
 if k=='HT07':
  expired=subprocess.check_output(['node','-e',"""console.log(require('jsonwebtoken').sign({id:2,role:'nhan_vien_le_tan'},require('./scripts/environment').loadTestEnv().JWT_SECRET,{expiresIn:-1}))"""],text=True).strip()
  p.evaluate("v=>localStorage.setItem('autocare_token',v)",expired);p.reload();wait(320)
  with p.expect_response(lambda r:'/api/vehicles' in r.url)as res:go('vehicles')
  msg=toast();check(res.value.status==401 and ('đăng nhập' in msg.lower() or visible('#login-page')) and not txt('#vehicle-table'),res.value.status,msg,'Màn hình đăng nhập',visible('#login-page'));return
 if k=='HT03':
  m=cards();check(m.get('Phụ tùng sắp hết')=='2',m);return
 if k=='HT06':
  go('parts');call('openPartModal')
  fields=['name','unit','price','stock','min-stock'];vs=['Bugi mới','bộ','120000','8','3']
  for f,v in zip(fields,vs):fill('part-'+f,v)
  call('savePart');reload();go('parts');click('button[onclick="openPartModal(5)"]');data=[val('part-'+f)for f in fields];check(data==vs,data);return
 if k in ['HT08','HT09']:
  i=4 if n==8 else 3;r=api('POST',f'repair-orders/{i}/parts',{'part_id':1,'qty':1})
  data=sql('select status,total_amount::int,(select count(*) from order_parts where order_id=%s),(select stock_qty from parts where id=1) from repair_orders where id=%s',(i,i))
  check(r.status==400 and data==([('huy',0,0,10)] if i==4 else [('da_thanh_toan',50000,0,10)]) and(i==4 or one('total from invoices where repair_order_id=3')==50000),r.status,r.text(),data);return
 if k in ('HT10','HT11','HT13'):
  op,tbl={10:('UPDATE OF total_amount','repair_orders'),11:('DELETE','order_parts'),13:('UPDATE OF status','repair_orders')}[n]
  sql("create function agfail() returns trigger language plpgsql as $$ begin raise exception 'AG_TEST_STOP'; end; $$; create trigger agfail before "+op+" on "+tbl+" for each row execute function agfail()")
  if n==10:r=api('POST','repair-orders/1/parts',{'part_id':1,'qty':1})
  if n==11:r=api('DELETE','repair-orders/5/parts/'+str(one('id from order_parts where order_id=5')))
  if n==13:r=api('POST','invoices',{'repair_order_id':2,'discount':0,'payment_method':'tien_mat'})
  sql('drop trigger agfail on '+tbl+';drop function agfail()')
  i={10:1,11:5,13:2}[n]
  data=sql('select status,total_amount::int,(select count(*) from order_parts where order_id=%s),(select stock_qty from parts where id=%s),(select count(*) from invoices where repair_order_id=%s) from repair_orders where id=%s',(i,2 if n==11 else 1,i,i))
  check(r.status==500 and data==[{10:('tiep_nhan',0,0,10,0),11:('dang_sua',400000,1,5,0),13:('hoan_thanh',500000,1,10,0)}[n]],r.status,r.text(),data);return
 if k=='HT12':
  r=api('POST','invoices',{'repair_order_id':2,'discount':0,'payment_method':'tien_mat'});i=r.json()['id']
  r=api('PUT','parts/1',dict(name='Lọc dầu',unit='cái',price=180000,stock_qty=10,min_stock=5))
  check(r.ok and one('price from parts where id=1')==180000,'Giá mới 180000')
  for path in ('invoices/'+str(i),'repair-orders/2'):
   obj=api('GET',path).json();a=obj['parts'][0];amount=int(obj.get('total',obj.get('total_amount')))
   check(amount==500000 and a['qty']==2 and int(a['price_at_time'])==150000,amount,a['qty'],a['price_at_time'])
  return
 if k=='HT14':
  p.set_viewport_size({'width':390,'height':844});go('reports');sel('report-period','month');fill('report-year',2026);call('loadReports');t=txt('#report-revenue-table')
  p.locator('#report-revenue-table').scroll_into_view_if_needed();details.append(t);layout(['#report-year','button[onclick="loadReports()"]']);check('2026'in t,t);return
 if k=='HT15':
  with p.expect_response(lambda r:'/reports/dashboard'in r.url and r.request.method=='GET')as res:reload()
  x=res.value;x.finished();ms=x.request.timing['responseEnd'];check(x.status==200 and 0<ms<=2000,x.status,ms,'ms');return
 go('repair-orders')
 def openorder(i):click(f'#order-table tr[onclick="viewOrderDetail({i})"]')
 if k in ('HT04','TC-ORD-22'):
  call('openRepairOrderModal');sel('ro-customer-id',1);sel('ro-vehicle-id',1)
  if k=='HT04':sel('ro-staff-id',2)
  fill('ro-condition','Xe rung' if k=='HT04' else 'Xe kêu khi phanh');call('saveRepairOrder')
  if k=='HT04':
   reload();go('repair-orders');openorder(6);t=txt('#order-detail-body');check('Lễ tân 1'in t and 'Xe rung'in t and '51A-123.45'in txt('#order-detail-title'),t[:225]);return
  check('PS0006'in txt('#order-detail-title') and 'Tiếp nhận'in txt('#order-detail-body')and one('count(*) from repair_orders')==6,'PS0006 Tiếp nhận')
  sel('od-status-sel','dang_sua');call('updateOrderStatus');check('Đang sửa'in txt('#order-detail-body') and val('od-status-sel')=='dang_sua','Đang sửa')
 if k in ('HT05','TC-ORD-22'):
  if k=='HT05':openorder(1)
  call('openAddServiceToOrder');sel('add-svc-id',1);fill('add-svc-qty',2 if k=='HT05' else 1);click('#quick-ok')
  t=txt('#order-detail-body .invoice-total-row.grand');check(('400.000'if k=='HT05' else '200.000')in t and 'Thay dầu'in txt('#order-detail-body'),t);return
 if k=='TC-INV-18':
  for i in [1,3,4,5,2]:
   openorder(i);check(visible('#order-detail-body button[onclick^="openInvoiceModal"]')==(i==2),i,visible('#order-detail-body button[onclick^="openInvoiceModal"]'));click('#modal-order-detail .btn-close')
  return
 if k not in ('HT02','TC-INV-12','TC-INV-17'):raise Exception(k)
 openorder(2);click('#order-detail-body button[onclick^="openInvoiceModal"]')
 if k=='TC-INV-12':
  ops=p.locator('#inv-payment option').all_text_contents();check(all(any(t in label for label in ops)for t in ['Tiền mặt','Chuyển khoản','Thẻ']),ops);return
 if k=='HT02':sel('inv-payment','the');fill('inv-discount',0)
 else:
  check('200.000'in txt('#inv-svc-total') and '300.000'in txt('#inv-parts-total'),txt('#inv-svc-total'),txt('#inv-parts-total'))
  fill('inv-discount',100000);p.locator('#inv-discount').blur();check('400.000'in txt('#inv-grand-total'),txt('#inv-grand-total'))
 call('createInvoice');msg=toast();data=sql("select total::int,discount::int,payment_method,created_by from invoices where repair_order_id=2")
 check(data==([(500000,0,'the',2)]if k=='HT02' else [(400000,100000,'tien_mat',2)]) and one('status from repair_orders where id=2')=='da_thanh_toan',msg,data)
 if k=='HT02':
  reload();go('invoices');click('#invoice-table tr[onclick="viewInvoiceDetail(2)"]');check('500.000'in txt('#inv-detail-body') and 'Thẻ' in txt('#invoice-table'),txt('#invoice-table')[:140])
 else:check('400.000' in msg and 'Đã thanh toán' in txt('#order-table tr[onclick="viewOrderDetail(2)"]'),msg)
ids=['M01_TC04', 'M01_TC06', 'M01_TC07', 'M01_TC08', 'M01_TC35', 'M01_TC17', 'M01_TC19', 'M01_TC20', 'M01_TC24', 'M01_TC25', 'M01_TC29', 'M01_TC30', 'M01_TC32', 'M01_TC31', 'M01_TC27', 'M01_TC28', 'M01_TC33', 'M01_TC34', 'M01_TC26', 'KH01', 'KH02', 'KH03', 'KH04', 'KH05', 'KH06', 'KH07', 'KH15', 'KH08', 'KH09', 'KH10', 'KH11', 'KH12', 'KH13', 'KH14', 'HT01', 'HT07', 'HT04', 'HT05', 'HT08', 'HT09', 'M02_TC30', 'M02_TC31', 'M02_TC32', 'M02_TC33', 'M02_TC26', 'M02_TC19', 'M02_TC07', 'M02_TC06', 'M02_TC14', 'M02_TC10', 'M02_TC18', 'M02_TC13', 'M02_TC20', 'M02_TC21', 'M02_TC29', 'M02_TC28', 'M02_TC27', 'M02_TC25', 'M02_TC24', 'DV01', 'DV02', 'DV03', 'DV04', 'DV05', 'DV06', 'DV07', 'DV08', 'DV09', 'DV10', 'HT02', 'HT03', 'HT06', 'HT10', 'HT11', 'HT12', 'HT13', 'HT14', 'HT15', 'TC-AUTH-20', 'TC-ORD-22', 'TC-INV-12', 'TC-INV-17', 'TC-INV-18']
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.getenv('AG_CHROMIUM'),args=['--disable-gpu'])
 for k in ids:
  if len(sys.argv)>1 and not any(k.startswith(x) for x in sys.argv[1:]):continue
  subprocess.run(['node','scripts/seed.js'],check=True,stdout=subprocess.DEVNULL)
  trace=[];details=[];result='Pass'
  p=browser.new_page(locale='vi-VN',timezone_id='UTC',viewport={'width':1366,'height':768})
  p.set_default_timeout(2200);p.route('**/*',route);p.on('dialog',lambda d:d.accept());p.on('response',lambda r:trace.append(r.request.method+' '+r.url.split('3000')[-1]+' '+str(r.status)) if ':3000/' in r.url else None)
  try:run(k)
  except AssertionError:result='Fail'
  except Exception as ex:result='Blocked';details.append(str(ex)[:180]);traceback.print_exc(limit=2)
  finally:
   print(json.dumps(dict(id=k,result=result,reason=' / '.join(details),trace=trace,at=dt.datetime.now(dt.timezone.utc).isoformat()),ensure_ascii=False),flush=True);p.close()
   sql('drop trigger if exists agfail on repair_orders;drop trigger if exists agfail on order_parts;drop function if exists agfail()')
 browser.close()
