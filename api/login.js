// POST /api/login  {wechat}  ->  {token, name}   (for students who already signed up, e.g. on a new phone)
const crypto = require('crypto');
const { pipe, cmd, hash, limited, ipKey, body, send, route } = require('../lib/db');

module.exports = route(['POST'], async (req, res) => {
  const b = await body(req);
  const wechat = String((b && b.wechat) || '').replace(/\s+/g, '');
  if (!/^[A-Za-z0-9_\-.+]{3,40}$/.test(wechat)) return send(res, 400, { error: 'Please enter a valid WeChat ID.' });
  if (await limited('rl:login:' + ipKey(req), 40, 3600)) return send(res, 429, { error: 'Too many tries from this network. Try again later.' });

  const id = await cmd('GET', 'wx:' + wechat.toLowerCase());
  const u = id ? hash(await cmd('HGETALL', 'user:' + id)) : {};
  if (!u.name) return send(res, 404, { error: 'No account with this WeChat ID. Check it, or choose “Sign up”.' });

  const token = crypto.randomBytes(24).toString('base64url');
  await pipe([['SET', 'tok:' + token, id, 'EX', 60 * 60 * 24 * 365], ['HSET', 'user:' + id, 'lastSeen', Date.now()]]);
  send(res, 200, { token, name: u.name });
});
