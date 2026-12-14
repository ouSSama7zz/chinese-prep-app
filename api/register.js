// POST /api/register  {name, wechat, consent:true}  ->  {token, name}
const { rpc, limited, newToken, tokenHash, ipKey, body, send, route, WECHAT_RE } = require('../lib/db');

const cleanName = s => String(s || '').replace(/[\u0000-\u001f<>]/g, '').replace(/\s+/g, ' ').trim();

module.exports = route(['POST'], async (req, res) => {
  const b = await body(req);
  if (!b) return send(res, 400, { error: 'Bad request' });
  const name = cleanName(b.name), wechat = String(b.wechat || '').replace(/\s+/g, '');
  if (name.length < 2 || name.length > 40) return send(res, 400, { error: 'Please enter your name (2–40 characters).' });
  if (!WECHAT_RE.test(wechat)) return send(res, 400, { error: 'Please enter a valid WeChat ID (letters, numbers, _ or -).' });
  if (b.consent !== true) return send(res, 400, { error: 'Please tick the box to agree.' });
  // a whole dorm can share one IP, so the limit is generous
  if (await limited('reg:' + ipKey(req), 30, 3600)) return send(res, 429, { error: 'Too many sign-ups from this network. Try again later.' });

  const ua = String(req.headers['user-agent'] || '');
  const device = /MicroMessenger/i.test(ua) ? 'WeChat' : /iPhone|iPad/i.test(ua) ? 'iPhone' : /Android/i.test(ua) ? 'Android' : 'Computer';
  const token = newToken();
  // same WeChat ID again (new phone, cleared browser) = same account, name updated
  const u = await rpc('app_register', { p_name: name, p_wechat: wechat, p_device: device, p_token_hash: tokenHash(token) });
  send(res, 200, { token, name: u.name });
});
