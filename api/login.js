// POST /api/login  {wechat}  ->  {token, name}   (students who already signed up, e.g. on a new phone)
const { rpc, limited, newToken, tokenHash, ipKey, body, send, route, WECHAT_RE } = require('../lib/db');

module.exports = route(['POST'], async (req, res) => {
  const b = await body(req);
  const wechat = String((b && b.wechat) || '').replace(/\s+/g, '');
  if (!WECHAT_RE.test(wechat)) return send(res, 400, { error: 'Please enter a valid WeChat ID.' });
  if (await limited('login:' + ipKey(req), 40, 3600)) return send(res, 429, { error: 'Too many tries from this network. Try again later.' });

  const token = newToken();
  const u = await rpc('app_login', { p_wechat: wechat, p_token_hash: tokenHash(token) });
  if (!u) return send(res, 404, { error: 'No account with this WeChat ID. Check it, or choose “Sign up”.' });
  send(res, 200, { token, name: u.name });
});
