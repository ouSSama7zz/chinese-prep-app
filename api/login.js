// POST /api/login  {wechat, email}  ->  {token, name, mail}   (students who already signed up, e.g. on a new phone)
// The email must match the account. An older account without an email gets this one.
const { rpc, limited, newToken, tokenHash, ipKey, body, send, route, WECHAT_RE } = require('../lib/db');
const { EMAIL_RE, cleanEmail } = require('../lib/mail');

module.exports = route(['POST'], async (req, res) => {
  const b = await body(req);
  const wechat = String((b && b.wechat) || '').replace(/\s+/g, '');
  if (!WECHAT_RE.test(wechat)) return send(res, 400, { error: 'Please enter a valid WeChat ID.' });
  const email = cleanEmail(b.email);
  if (!EMAIL_RE.test(email)) return send(res, 400, { error: 'Please use a Gmail or Outlook address (…@gmail.com or …@outlook.com).' });
  if (await limited('login:' + ipKey(req), 40, 3600)) return send(res, 429, { error: 'Too many tries from this network. Try again later.' });

  const token = newToken();
  // slow down guessing the email of one account
  if (await limited('loginid:' + tokenHash(wechat.toLowerCase()).slice(0, 20), 15, 3600)) return send(res, 429, { error: 'Too many tries for this WeChat ID. Wait an hour, or message the class study commissioner.' });
  let u, mail = true;
  try { u = await rpc('app_login_mail', { p_wechat: wechat, p_token_hash: tokenHash(token), p_email: email }); }
  catch (e) { if (e.code !== 'NO_SCHEMA') throw e; u = await rpc('app_login', { p_wechat: wechat, p_token_hash: tokenHash(token) }); mail = false; } // latest schema.sql not run yet
  if (!u) return send(res, 404, { error: 'No account with this WeChat ID. Check it, or choose “Sign up”.' });
  if (u.err === 'mail') return send(res, 409, { error: 'This email does not match your account. Use the email you signed up with, or message the class study commissioner.' });
  send(res, 200, { token, name: u.name, mail });
});
