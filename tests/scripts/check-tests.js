'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { ROOT } = require('./environment');

function walk(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap(entry => {
    const file = path.join(dir, entry.name);
    return entry.isDirectory() ? walk(file) : file.endsWith('.js') ? [file] : [];
  });
}
function range(group, count, omit = []) {
  return Array.from({ length: count }, (_, i) => i + 1).filter(n => !omit.includes(n))
    .map(n => `TC-${group}-${String(n).padStart(2, '0')}`);
}
// Danh mục đúng 82 mã từ Test Case.xlsx.pdf, gồm 77 API + 5 E2E.
const EXPECTED = {
  'phase2/api.cy.js': range('GD',30),
  'phase2/ui.cy.js': range('GD',37).slice(30),
  'api/auth.cy.js': range('AUTH', 19),
  'api/orders.cy.js': range('ORD', 21),
  'api/parts.cy.js': range('PRT', 22),
  'api/invoices.cy.js': range('INV', 18, [12, 17, 18]),
  'ui/login.cy.js': ['TC-AUTH-20'],
  'ui/orders.cy.js': ['TC-ORD-22'],
  'ui/invoices.cy.js': ['TC-INV-12', 'TC-INV-17', 'TC-INV-18'],
  'ui/dashboard.phase2.cy.js': range('DASH', 5),
};
function check() {
  const files = [path.join(ROOT, 'cypress.config.js'), ...walk(path.join(ROOT, 'cypress')), ...walk(path.join(ROOT, 'scripts'))];
  const found = new Set();
  const ids = new Set();
  for (const file of files) {
    const source = fs.readFileSync(file, 'utf8');
    const script = new vm.Script(source, { filename: path.relative(ROOT, file) });
    if (!file.endsWith('.cy.js')) continue;
    const relative = path.relative(path.join(ROOT, 'cypress/e2e'), file).split(path.sep).join('/');
    if (!EXPECTED[relative]) throw new Error(`Spec chưa có ánh xạ Test Case: ${relative}`);
    found.add(relative);
    if (/\b(?:it|describe|context|specify)\.(?:only|skip)\s*\(/.test(source)) throw new Error(`Không dùng .only/.skip: ${file}`);
    if (/apiTestRequest|apiTestLogin|runApiReads|allowApiWrites|liveUi/.test(source)) throw new Error(`Còn cấu hình test cũ: ${file}`);
    if (/req\.reply\s*\(|fixture\s*:|forceNetworkError\s*:/.test(source)) throw new Error(`Không giả lập API: ${file}`);
    if (!source.includes("cy.task('db:seed')")) throw new Error(`Thiếu db:seed: ${file}`);
    if (relative.startsWith('ui/') && !source.includes('cy.useLocalApi()')) throw new Error(`Thiếu useLocalApi: ${file}`);
    const actual = [];
    // Chỉ đăng ký test để thu thập tiêu đề; không chạy hook hoặc thân test, không cần Cypress binary.
    const register = (title, fn) => {
      if (typeof fn !== 'function') throw new Error(`Test chưa có nội dung: ${title}`);
      const match = String(title).match(/^(TC-[A-Z]+-\d{2})\s+–\s+.+/);
      if (!match) throw new Error(`Tiêu đề không hợp lệ: ${title}`);
      if (ids.has(match[1])) throw new Error(`Mã TC bị trùng: ${match[1]}`);
      ids.add(match[1]);
      actual.push(match[1]);
    };
    script.runInNewContext({
      describe: (_title, fn) => fn(), it: register,
      beforeEach: () => {}, afterEach: () => {}, before: () => {}, after: () => {},
      require: request => {
        if (request !== '../../support/assertions') throw new Error(`Import cần kiểm tra thủ công: ${request}`);
        return require(path.join(ROOT, 'cypress/support/assertions'));
      },
    }, { timeout: 1000 });
    if (actual.slice().sort().join(',') !== EXPECTED[relative].slice().sort().join(',')) {
      throw new Error(`Sai ánh xạ ${relative}. Mong đợi ${EXPECTED[relative].join(', ')}; có ${actual.join(', ')}.`);
    }
  }
  for (const spec of Object.keys(EXPECTED)) {
    if (!found.has(spec)) throw new Error(`Thiếu spec: ${spec}`);
  }
  console.log(`Kiểm tra đạt: ${files.length} file JavaScript; đúng 82 mã PDF (77 API + 5 UI), không thiếu/trùng; 5 ca dashboard riêng và 37 ca GD.`);
  return ids.size;
}
module.exports = { check };
if (require.main === module) {
  try { check(); } catch (error) { console.error(error.message); process.exitCode = 1; }
}

// Lab 2/3/4. Run: node scripts/check-tests.js --unit ../backend/server.js
if (require.main === module && process.argv[2] === '--unit') {
  const assert = require('node:assert/strict');
  const source = fs.readFileSync(process.argv[3] || path.join(ROOT, '../backend/server.js'), 'utf8');
  const sha = require('node:crypto').createHash('sha256').update(source).digest('hex');
  console.log(new Date().toISOString(), process.version, 'server.js SHA256', sha);
  const ctx = { JWT_SECRET: 'fixture' };
  const names = ['function auth(', 'function adminOnly(', 'class HttpError ', 'function toPositiveInt('];
  const functions = names.map(key => {
    const start = source.indexOf(key), end = source.indexOf('\n}', start);
    assert(start >= 0 && end > start, key);
    return source.slice(start, end+2);
  });
  vm.runInNewContext(functions.join('\n'), ctx, {timeout:1000});
  let passed=0, failed=0;
  function unit(id, fn) {
    try { fn(); console.log(id,'PASS'); passed++; }
    catch (err) { console.error(id,'FAIL',err.message); failed++; process.exitCode=1; }
  }
  function fixture() {
    const f={calls:0, verify:0, status(n){this.code=n;return this;},json(o){this.body=o;}};
    f.next=()=>f.calls++;
    return f;
  }
  [undefined,'sample','Bearer rejected','Bearer accepted'].forEach((header,i)=>unit('UT-AUTH-0'+(i+1),()=>{
    const req={headers:{authorization:header}}, f=fixture(), user={id:1};
    ctx.jwt={verify(token,secret){f.verify++;f.token=token;f.secret=secret;if(i===2)throw Error('stub');return user;}};
    ctx.auth(req,f,f.next);
    assert.equal(f.verify,i<2?0:1);
    if(i>=2){assert.equal(f.token,header.slice(7));assert.equal(f.secret,'fixture');}
    assert.equal(f.calls,i===3?1:0);
    assert.equal(req.user,i===3?user:undefined);
    assert.equal(f.code,i===3?undefined:401);
    if(i!==3) assert.equal(f.body.error,i===2?'Token không hợp lệ':'Chưa đăng nhập');
  }));
  ['quan_ly','nhan_vien_le_tan'].forEach((role,i)=>unit('UT-ROLE-0'+(i+1),()=>{
    const f=fixture();ctx.adminOnly({user:{role}},f,f.next);
    assert.equal(f.calls,1-i);assert.equal(f.code,i?403:undefined);
    if(i)assert.equal(f.body.error,'Không có quyền');
  }));
  [[3,undefined,3],[' 2 ',undefined,2],[1,undefined,1],[0],[-1],[1.5],['abc'],[undefined,1,1],[undefined],[1000000,undefined,1000000],[1000001]].forEach(([v,d,n],i)=>unit('UT-QTY-'+String(i+1).padStart(2,'0'),()=>{
    if(n!==undefined)assert.equal(ctx.toPositiveInt(v,d),n);
    else assert.throws(()=>ctx.toPositiveInt(v,d),e=>e.status===400 && e.message===(i===5?'Số lượng phải là số nguyên':'Số lượng không hợp lệ'));
  }));
  console.log('Unit:',passed,'PASS,',failed,'FAIL');
}
