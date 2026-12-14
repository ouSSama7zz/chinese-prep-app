// Shared helpers: Upstash Redis over its REST API (no npm packages needed).
const crypto = require('crypto');

const DB_URL = (process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || '').replace(/\/$/, '');
const DB_TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || '';

// Run several Redis commands in one HTTP request. Returns one result per command.
async function pipe(cmds) {
  if (!DB_URL || !DB_TOKEN) throw Object.assign(new Error('Database is not connected'), { code: 'NO_DB' });
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), 8000);
  try {
    const r = await fetch(DB_URL + '/pipeline', {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + DB_TOKEN, 'Content-Type': 'application/json' },
      body: JSON.stringify(cmds.map(c => c.map(String))),
      signal: ctl.signal,
    });
    if (!r.ok) throw new Error('Database HTTP ' + r.status);
    const out = await r.json();
    return out.map(x => { if (x.error) throw new Error('Database: ' + x.error); return x.result; });
  } finally { clearTimeout(timer); }
}
const cmd = async (...c) => (await pipe([c]))[0];

// Redis returns hashes as [k1, v1, k2, v2, ...]
const hash = a => { const o = {}; for (let i = 0; a && i < a.length; i += 2) o[a[i]] = a[i + 1]; return o; };

// Fixed-window rate limit. Returns true when the caller is over the limit.
async function limited(key, max, seconds) {
  const [, n] = await pipe([['SET', key, 0, 'EX', seconds, 'NX'], ['INCR', key]]);
  return n > max;
}

// Day in China time (UTC+8), e.g. "2026-12-14"
const day = (t = Date.now()) => new Date(t + 8 * 3600e3).toISOString().slice(0, 10);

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

// Wrap a handler: method check + uniform error replies (no internal details leak to clients).
const route = (methods, fn) => async (req, res) => {
  if (!methods.includes(req.method)) { res.setHeader('Allow', methods.join(', ')); return send(res, 405, { error: 'Method not allowed' }); }
  try { await fn(req, res); }
  catch (e) {
    console.error(e);
    send(res, 503, { error: e.code === 'NO_DB' ? 'Server database is not set up yet' : 'Server error, try again later' });
  }
};

module.exports = { pipe, cmd, hash, limited, day, ipKey, body, send, route };
