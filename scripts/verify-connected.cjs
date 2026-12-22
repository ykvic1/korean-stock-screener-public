const fs = require('node:fs');
const vm = require('node:vm');

const PUBLIC_URL = 'https://ykvic1.github.io/screener/';
const kst = d => new Date(d.getTime() + 9 * 3600000).toISOString().replace('Z', '+09:00');
const day = d => kst(d).slice(0, 10);

async function audit({expected, auditDay, fetcher = fetch, clock = () => new Date()}) {
  const record = {
    audit_day_kst: auditDay, expected_asof: expected, observed_asof: null,
    checked_at_kst: null, public_http_status: null,
    access: 'UNCONFIRMED', prior_session_rankings: 'UNCONFIRMED',
    before_0800: 'UNCONFIRMED'
  };
  try {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(expected || '') ||
        !/^\d{4}-\d{2}-\d{2}$/.test(auditDay || '') || expected >= auditDay)
      throw Error('Expected KRX session unavailable');
    const res = await fetcher(PUBLIC_URL + '?health=' + clock().getTime(),
      {cache:'no-store', credentials:'omit', signal:AbortSignal.timeout(30000)});
    record.public_http_status = Number.isInteger(res.status) ? res.status : null;
    if (!res.ok) { record.access = 'FAIL'; throw Error('Public page HTTP failure'); }
    const html = await res.text();
    const code = html.split('// CONNECTED_ENGINE_START')[1]?.split('// CONNECTED_ENGINE_END')[0];
    if (!code) { record.access = 'FAIL'; throw Error('Public page unavailable or unexpected'); }
    record.access = 'PASS';
    const context = vm.createContext({
      fetch: (url, opts) => fetcher(url, {...opts, cache:'no-store', signal:AbortSignal.timeout(60000)})
    });
    vm.runInContext(code, context);
    const {result} = await vm.runInContext('fetchConnected()', context);
    record.observed_asof = result?.asof || null;
    record.prior_session_rankings = result?.asof === expected && result.ranked_total > 0 &&
      Array.isArray(result.rows) && result.rows.length === result.ranked_total ? 'PASS' : 'FAIL';
  } catch (e) {
    if (record.access === 'UNCONFIRMED' && /^\d{4}-\d{2}-\d{2}$/.test(expected || ''))
      record.access = 'FAIL';
    // The public log contains only aggregate operational state, never source payloads/errors.
  }
  const finished = clock();
  record.checked_at_kst = kst(finished);
  if (record.access === 'PASS' && record.prior_session_rankings === 'PASS' && day(finished) === auditDay &&
      kst(finished).slice(11, 19) < '08:00:00')
    record.before_0800 = 'PASS';
  // A late successful observation cannot establish or disprove an earlier successful refresh.
  return record;
}

function report(record) {
  console.log('PUBLIC_MORNING_CHECK ' + JSON.stringify(record));
  if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, [
    '### Public V1 morning check (KST)',
    '', '| Check | Result |', '|---|---|',
    '| Public page access | ' + record.access + ' |',
    '| Previous KRX session rankings | ' + record.prior_session_rankings + ' |',
    '| Verified before 08:00 | ' + record.before_0800 + ' |',
    '', 'Expected session: ' + record.expected_asof,
    'Observed session: ' + (record.observed_asof || 'unavailable'),
    'Observed at: ' + record.checked_at_kst,
    '', 'UNCONFIRMED is not evidence of a missed publication deadline. Review earlier runs for the same audit day.', ''
  ].join('\n'));
}
if (require.main === module) audit({expected:process.env.EXPECTED_KRX_ASOF, auditDay:process.env.AUDIT_DAY_KST})
  .then(r => { report(r); if (r.access !== 'PASS' || r.prior_session_rankings !== 'PASS') process.exitCode = 1; })
  .catch(() => { console.error('PUBLIC_MORNING_CHECK unavailable'); process.exitCode = 1; });

module.exports = {audit};
