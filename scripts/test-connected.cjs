const {test} = require('node:test');
const assert = require('node:assert/strict');
const {audit} = require('./verify-connected.cjs');
const expected='2026-12-21', auditDay='2026-12-22';
const run=(stamp, data=expected, mode='ok')=>audit({expected,auditDay,clock:()=>new Date(stamp),fetcher:async(url)=>{
  assert.ok(url.startsWith('https://ykvic1.github.io/screener/?health='));
  if(mode==='offline') throw Error('network');
  if(mode==='http') return {ok:false};
  const html=mode==='invalid'?'unavailable':`// CONNECTED_ENGINE_START
async function fetchConnected(){ return {result:{asof:'${data}',ranked_total:1,rows:[{}]}}; }
// CONNECTED_ENGINE_END`;
  return {ok:true,text:async()=>html};
}});
test('successful observation before 08:00 KST',async()=>{
  const r=await run('2026-12-21T22:59:59Z');
  assert.deepEqual([r.access,r.prior_session_rankings,r.before_0800],['PASS','PASS','PASS']);
});
test('08:00 and later cannot prove earlier observation',async()=>{
  for(const time of ['2026-12-21T23:00:00Z','2026-12-22T03:23:32Z']){
    const r=await run(time);
    assert.deepEqual([r.access,r.prior_session_rankings,r.before_0800],['PASS','PASS','UNCONFIRMED']);
  }
});
test('stale rank date is not a successful update',async()=>{
  const r=await run('2026-12-21T22:52:00Z','2026-12-18');
  assert.deepEqual([r.access,r.prior_session_rankings,r.before_0800],['PASS','FAIL','UNCONFIRMED']);
});
test('site failure and invalid HTML do not pass',async()=>{
  for(const mode of ['http','offline','invalid']){
    const r=await run('2026-12-21T22:52:00Z',expected,mode);
    assert.deepEqual([r.access,r.prior_session_rankings,r.before_0800],['FAIL','UNCONFIRMED','UNCONFIRMED']);
  }
});
test('different-day observation is not backdated',async()=>{
  const r=await run('2026-12-22T22:30:00Z');
  assert.equal(r.before_0800,'UNCONFIRMED');
});