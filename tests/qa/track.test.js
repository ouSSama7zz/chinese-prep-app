// node --test tests/qa/track.test.js   (fake Supabase on 127.0.0.1, invented key)
// QA_ROOT=<folder with api/ lib/> tests a copy instead.
const test = require('node:test'), assert = require('node:assert'), http = require('http'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const { Readable } = require('stream');
const REPO = path.resolve(__dirname, '../..'), ROOT = process.env.QA_ROOT ? path.resolve(process.env.QA_ROOT) : REPO;
const PAGES = [...new Set([...fs.readFileSync(path.join(REPO, 'index.html'), 'utf8').split('<nav><div class="wrap">')[1].split('</nav>')[0].matchAll(/<button data-v="([a-z]+)"/g)].map(m => m[1]))];
const GOOD = 'invented-token', sha = t => crypto.createHash('sha256').update(t).digest('hex');
let saved = [], calls = 0, mode = 'ok', fake, app, url;

const FAIL = { dberror: [500, '{"message":"SECRET-DETAIL relation app.events"}'], expired: [401, '{"message":"Invalid API key SECRET-DETAIL"}'],
  noschema: [404, '{"code":"PGRST202","message":"SECRET-DETAIL"}'], garbage: [200, '<html>SECRET-DETAIL'] };

test.before(async () => {
  fake = http.createServer((q, r) => { let s = ''; q.on('data', d => s += d); q.on('end', () => {
    calls++;
    if (mode === 'hang') return;
    if (FAIL[mode]) { r.statusCode = FAIL[mode][0]; return r.end(FAIL[mode][1]); }
    const a = JSON.parse(s), ok = q.url === '/rest/v1/rpc/app_track' && a.p_token_hash === sha(GOOD);
    if (ok) saved.push(a);
    r.end(String(ok));
  }); });
  await new Promise(ok => fake.listen(0, '127.0.0.1', ok));
  process.env.SUPABASE_URL = `http://127.0.0.1:${fake.address().port}`;
  process.env.SUPABASE_SECRET_KEY = 'sb_secret_invented';
  delete process.env.SUPABASE_SERVICE_ROLE_KEY;
  console.error = () => {};
  const handler = require(path.join(ROOT, 'api/track.js'));
  app = http.createServer(handler);
  await new Promise(ok => app.listen(0, '127.0.0.1', ok));
  url = `http://127.0.0.1:${app.address().port}/api/track`;
});
test.after(() => { for (const s of [fake, app]) { s.closeAllConnections(); s.close(); } });
test.beforeEach(() => { saved = []; calls = 0; mode = 'ok'; });

async function call(payload, method = 'POST') {
  const r = await fetch(url, { method, body: method === 'GET' ? undefined : typeof payload === 'string' ? payload : JSON.stringify(payload), signal: AbortSignal.timeout(12000) });
  return { status: r.status, text: await r.text() };
}
const view = (v, more) => ({ token: GOOD, ev: 'view', v, s: 'C', ...more });

test('every menu page and wechat is saved under its own name', async () => {
  assert.ok(PAGES.length >= 12, 'menu not found: ' + PAGES);
  const wrong = [];
  for (const v of [...PAGES, 'wechat']) {
    saved = [];
    const r = await call(view(v));
    if (r.status !== 204 || saved[0]?.p_section !== v) wrong.push(`${v} -> ${r.status} ${saved[0]?.p_section}`);
  }
  assert.deepStrictEqual(wrong, []);
});
test('unknown or missing page is saved as plan; open event and token hash', async () => {
  for (const v of ['nope', '', undefined, 7, 'PLAN', '__proto__']) {
    saved = [];
    assert.strictEqual((await call(view(v))).status, 204);
    assert.strictEqual(saved[0].p_section, 'plan', String(v));
  }
  saved = [];
  await call({ token: GOOD, ev: 'open', v: 'quiz', s: 'zzz' });
  assert.deepStrictEqual(saved[0], { p_token_hash: sha(GOOD), p_ev: 'open', p_section: 'quiz', p_subject: 'L' });
});
test('bad event, missing token, broken JSON: 400, database not called', async () => {
  const bad = [view('plan', { ev: 'click' }), view('plan', { ev: undefined }), view('plan', { token: undefined }), view('plan', { token: '' }),
    view('plan', { token: 123 }), '{"token":', '', 'null', '"text"', '[]'];
  for (const p of bad) assert.strictEqual((await call(p)).status, 400, JSON.stringify(p));
  assert.strictEqual(calls, 0);
});
test('wrong method: 405, database not called', async () => {
  for (const m of ['GET', 'PUT', 'DELETE']) assert.strictEqual((await call(view('plan'), m)).status, 405, m);
  assert.strictEqual(calls, 0);
});
test('unknown token: 401, nothing saved', async () => {
  const r = await call(view('plan', { token: 'someone-else' }));
  assert.strictEqual(r.status, 401);
  assert.strictEqual(saved.length, 0);
});
for (const m of ['dberror', 'expired', 'noschema', 'garbage', 'hang']) test(`database ${m}: short error without details`, async () => {
  mode = m;
  const r = await call(view('plan'));
  assert.strictEqual(r.status, 503);
  assert.ok(r.text.length < 100 && !/SECRET|sb_secret|127\.0\.0\.1|supabase\.co| at /i.test(r.text), r.text);
});
test('oversized body: error, database not called', async () => {
  const r = await call('x'.repeat(20000));
  assert.ok(r.status >= 400, r.status);
  assert.strictEqual(calls, 0);
});
