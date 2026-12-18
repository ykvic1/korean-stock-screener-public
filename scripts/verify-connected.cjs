const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const code=fs.readFileSync('index.html','utf8').split('// CONNECTED_ENGINE_START')[1].split('// CONNECTED_ENGINE_END')[0];
const context=vm.createContext({fetch:(url,opts)=>fetch(url,{...opts,signal:AbortSignal.timeout(90000)})});
vm.runInContext(code,context);
(async()=>{const p=await vm.runInContext('fetchConnected()',context);const d=p.result;assert.ok(d.ranked_total>0);assert.equal(d.rows.length,d.ranked_total);assert.ok(d.rows.every((r,i)=>r.rank===i+1&&Number.isFinite(r.score)&&Object.values(r.areas).every(Number.isFinite)&&r.history.at(-1)===r.rank));console.log('Personal Pages HTTP and projection verified:',d.asof,'rankings:',d.ranked_total,'short candidates:',d.rows.filter(r=>r.short_term).length,'history days:',d.history_dates.length,'short source coverage:',p.covered.size)})().catch(e=>{console.error(e.message);process.exitCode=1});
