const fs=require('fs'),cfg=require('./cypress.config.js'),specs=[];
let tasks,hook,queue,trace;
cfg.e2e.setupNodeEvents((k,v)=>tasks=v,{baseUrl:cfg.env.apiUrl,env:cfg.env});
global.expect=require('chai').expect;
global.describe=(title,fn)=>{hook=null;fn()};global.beforeEach=fn=>hook=fn;
global.it=(name,fn)=>specs.push({name,fn,hook});
function append(fn){queue.push(fn);return chain}
const chain={then(fn){return append(async v=>{let q=queue;queue=[];let r=fn(v);let x=await run(v);queue=q;return r===chain||r===undefined?x:r})},its(k){return append(v=>v[k])},should(k,v){return append(x=>{expect(x)[k](v);return x})}};
async function run(v){while(queue.length)v=await queue.shift()(v);return v}
global.cy={task:(k,b)=>append(()=>tasks[k](b)),then:f=>chain.then(f),request:({url,method,headers,body})=>append(async()=>{
 if(!url.startsWith('http://localhost:3000/'))throw Error('local only');
 const res=await fetch(url,{method,headers:{...headers,'Content-Type':'application/json'},body:body==null?undefined:JSON.stringify(body)});
 const data=await res.json(); trace.push(method+' '+url.slice(21)+' '+res.status+(data.error?' '+data.error:''));return {body:data,status:res.status}
})};
global.Cypress={env:k=>cfg.env[k],Commands:{add:(k,fn)=>cy[k]=fn}};
require('./cypress/support/commands.js');
for(const f of ['auth','orders','parts','invoices'])require('./cypress/e2e/api/'+f+'.cy.js');
(async()=>{for(const t of specs){queue=[];trace=[];let result='Pass',reason='';
try{t.hook();t.fn();await run()}catch(e){result=e.name==='AssertionError'?'Fail':'Blocked';reason=e.message}
console.log(JSON.stringify({id:t.name.split(' ')[0],result,reason,trace,at:new Date().toISOString()}))}})()
