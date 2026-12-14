// GET  /api/progress           header x-token          -> {data, savedAt}   (401 = log in again)
// POST /api/progress  {token, data, savedAt}             -> 204               (also accepts sendBeacon text/plain)
const { rpc, limited, tokenHash, send, route } = require('../lib/db');

async function readBody(req) {
  let b = req.body;
  if (b === undefined) b = await new Promise((ok, no) => { let s = ''; req.on('data', d => { s += d; if (s.length > 2e6) no(new Error('too big')); }); req.on('end', () => ok(s)); req.on('error', no); });
  if (typeof b === 'string' || Buffer.isBuffer(b)) { try { b = JSON.parse(String(b)); } catch { b = null; } }
  return b && typeof b === 'object' ? b : null;
}
// only the app's own keys, as strings, size-capped
function clean(d) {
  if (!d || typeof d !== 'object' || Array.isArray(d)) return null;
  const out = {};
  for (const [k, v] of Object.entries(d)) {
    if (!/^(write15-|w15-)[\w-]{1,40}$/.test(k) || typeof v !== 'string') continue;
    if (['w15-tok', 'w15-name', 'w15-pend', 'w15-savedAt'].includes(k)) continue;
    out[k] = v;
  }
  return JSON.stringify(out).length <= 1.5e6 ? out : null;
}

module.exports = route(['GET', 'POST'], async (req, res) => {
  if (req.method === 'GET') {
    const token = String(req.headers['x-token'] || '').slice(0, 64);
    if (!token) return send(res, 401, { error: 'Please log in again' });
    const r = await rpc('app_load_progress', { p_token_hash: tokenHash(token) });
    if (!r || !r.ok) return send(res, 401, { error: 'Please log in again' });
    return send(res, 200, { data: r.data || null, savedAt: r.savedAt || 0 });
  }
  const b = await readBody(req);
  const token = b && typeof b.token === 'string' ? b.token.slice(0, 64) : '';
  const data = clean(b && b.data), savedAt = Math.floor(Number(b && b.savedAt));
  if (!token || !data || !(savedAt > 0) || savedAt > Date.now() + 864e5) return send(res, 400, { error: 'Bad request' });
  const h = tokenHash(token);
  if (await limited('prog:' + h.slice(0, 20), 240, 3600)) return send(res, 429, { error: 'Too many saves' });
  const ok = await rpc('app_save_progress', { p_token_hash: h, p_data: data, p_saved_at: savedAt });
  if (!ok) return send(res, 401, { error: 'Please log in again' });
  send(res, 204);
});
