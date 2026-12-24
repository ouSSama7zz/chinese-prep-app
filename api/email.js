// GET  /api/email   header x-token                 -> {ready, has, email, off}
// POST /api/email   {token, email} or {token, off:true|false}  -> {ok}      (401 = log in again)
const { rpc, limited, tokenHash, body, send, route } = require('../lib/db');
const { EMAIL_RE, cleanEmail } = require('../lib/mail');

module.exports = route(['GET', 'POST'], async (req, res) => {
  if (req.method === 'GET') {
    const token = String(req.headers['x-token'] || '').slice(0, 64);
    if (!token) return send(res, 401, { error: 'Please log in again' });
    let r;
    try { r = await rpc('app_mail_state', { p_token_hash: tokenHash(token) }); }
    catch (e) { if (e.code === 'NO_SCHEMA') return send(res, 200, { ready: false }); throw e; } // latest schema.sql not run yet: do not ask students
    if (!r || !r.ok) return send(res, 401, { error: 'Please log in again' });
    return send(res, 200, { ready: true, has: !!r.email, email: r.email || '', off: !!r.off });
  }
  const b = await body(req), token = b && typeof b.token === 'string' ? b.token.slice(0, 64) : '';
  if (!token) return send(res, 400, { error: 'Bad request' });
  const h = tokenHash(token);
  if (await limited('mail:' + h.slice(0, 20), 20, 3600)) return send(res, 429, { error: 'Too many changes. Try again later.' });
  if (typeof b.off === 'boolean') {
    const ok = await rpc('app_mail_off', { p_token_hash: h, p_off: b.off });
    return ok ? send(res, 200, { ok: true }) : send(res, 401, { error: 'Please log in again' });
  }
  const email = cleanEmail(b.email);
  if (!EMAIL_RE.test(email)) return send(res, 400, { error: 'Please use a Gmail or Outlook address (…@gmail.com or …@outlook.com).' });
  const ok = await rpc('app_set_email', { p_token_hash: h, p_email: email });
  return ok ? send(res, 200, { ok: true }) : send(res, 401, { error: 'Please log in again' });
});
