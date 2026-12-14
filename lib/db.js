// Shared server helpers. Database: Supabase (Postgres), called through its REST API — no npm packages needed.
// Every database action is a SQL function from supabase/schema.sql; tables are not reachable from the public API.
const crypto = require('crypto');

const SB_URL = (process.env.SUPABASE_URL || process.env.NEXT_PUBLIC_SUPABASE_URL || '').replace(/\/$/, '');
const SB_KEY = process.env.SUPABASE_SECRET_KEY || process.env.SUPABASE_SERVICE_ROLE_KEY || '';

// Call a SQL function. New sb_secret_ keys go in the apikey header only; legacy service_role JWTs also need Authorization.
async function rpc(fn, args) {
  if (!SB_URL || !SB_KEY) throw Object.assign(new Error('Supabase is not connected'), { code: 'NO_DB' });
  const headers = { apikey: SB_KEY, 'Content-Type': 'application/json' };
  if (SB_KEY.startsWith('eyJ')) headers.Authorization = 'Bearer ' + SB_KEY;
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 8000);
  try {
    const r = await fetch(`${SB_URL}/rest/v1/rpc/${fn}`, { method: 'POST', headers, body: JSON.stringify(args || {}), signal: ctl.signal });
    const text = await r.text();
    if (!r.ok) {
      const e = new Error(`Supabase ${fn} failed: HTTP ${r.status} ${text.slice(0, 300)}`);
      if (r.status === 404 || /PGRST202|42883/.test(text)) e.code = 'NO_SCHEMA'; // functions not created yet
      throw e;
    }
    return text ? JSON.parse(text) : null;
  } finally { clearTimeout(timer); }
}

// true when this key is over max hits in the time window
const limited = (key, max, seconds) => rpc('app_rate_hit', { p_key: key, p_max: max, p_seconds: seconds });
const hits = (key, seconds) => rpc('app_rate_count', { p_key: key, p_seconds: seconds });

const newToken = () => crypto.randomBytes(24).toString('base64url');
const tokenHash = t => crypto.createHash('sha256').update(String(t)).digest('hex'); // only hashes are stored

const ip = req => String(req.headers['x-forwarded-for'] || req.socket?.remoteAddress || '').split(',')[0].trim();
const ipKey = req => crypto.createHash('sha256').update(ip(req)).digest('hex').slice(0, 16); // never store raw IPs

async function body(req) {
  let b = req.body;
  if (b === undefined) { // local runs: read the stream ourselves
    b = await new Promise((ok, no) => { let s = ''; req.on('data', d => { s += d; if (s.length > 1e4) no(new Error('too big')); }); req.on('end', () => ok(s)); req.on('error', no); });
  }
  if (typeof b === 'string' || Buffer.isBuffer(b)) { try { b = JSON.parse(String(b) || '{}'); } catch { b = null; } }
  return b && typeof b === 'object' ? b : null;
}

function send(res, code, obj) {
  res.statusCode = code;
  res.setHeader('Cache-Control', 'no-store');
  if (obj === undefined) return res.end();
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.end(JSON.stringify(obj));
}

const WECHAT_RE = /^[A-Za-z0-9_\-.+]{3,40}$/;

// Wrap a handler: method check + uniform error replies (no internal details reach the browser).
const route = (methods, fn) => async (req, res) => {
  if (!methods.includes(req.method)) { res.setHeader('Allow', methods.join(', ')); return send(res, 405, { error: 'Method not allowed' }); }
  try { await fn(req, res); }
  catch (e) {
    console.error(e);
    const msg = e.code === 'NO_DB' ? 'Server database is not connected yet'
      : e.code === 'NO_SCHEMA' ? 'Database tables are not set up yet (run supabase/schema.sql)'
      : 'Server error, try again later';
    send(res, 503, { error: msg });
  }
};

module.exports = { rpc, limited, hits, newToken, tokenHash, ipKey, body, send, route, WECHAT_RE };
