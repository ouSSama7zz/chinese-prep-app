// POST /api/register  {name, wechat, consent:true}  ->  {token, name}
const crypto = require('crypto');
const { pipe, cmd, limited, ipKey, body, send, route } = require('../lib/db');

const cleanName = s => String(s || '').replace(/[\u0000-\u001f<>]/g, '').replace(/\s+/g, ' ').trim();
const cleanWx = s => String(s || '').replace(/\s+/g, '');

module.exports = route(['POST'], async (req, res) => {
  const b = await body(req);
  if (!b) return send(res, 400, { error: 'Bad request' });
  const name = cleanName(b.name), wechat = cleanWx(b.wechat);
  if (name.length < 2 || name.length > 40) return send(res, 400, { error: 'Please enter your name (2–40 characters).' });
  if (!/^[A-Za-z0-9_\-.+]{3,40}$/.test(wechat)) return send(res, 400, { error: 'Please enter a valid WeChat ID (letters, numbers, _ or -).' });
  if (b.consent !== true) return send(res, 400, { error: 'Please tick the box to agree.' });
  // a whole dorm can share one IP, so the limit is generous
  if (await limited('rl:reg:' + ipKey(req), 30, 3600)) return send(res, 429, { error: 'Too many sign-ups from this network. Try again later.' });

  const now = Date.now(), wkey = 'wx:' + wechat.toLowerCase();
  const ua = String(req.headers['user-agent'] || '');
  const device = (/MicroMessenger/i.test(ua) ? 'WeChat' : /iPhone|iPad/i.test(ua) ? 'iPhone' : /Android/i.test(ua) ? 'Android' : 'Computer');

  let id = await cmd('GET', wkey);
  if (id && !(await cmd('EXISTS', 'user:' + id))) { await cmd('DEL', wkey); id = null; } // stale link to a deleted person
  if (!id) {
    id = 'u' + (await cmd('INCR', 'users:seq'));
    const [ok] = await pipe([['SET', wkey, id, 'NX']]);
    if (ok === null) id = await cmd('GET', wkey); // someone registered the same WeChat at the same moment
    else await pipe([['HSET', 'user:' + id, 'name', name, 'wechat', wechat, 'created', now, 'lastSeen', now, 'device', device, 'opens', 0],
                     ['ZADD', 'users', now, id]]);
  }
  // returning user (new phone or cleared browser): keep the account, update name and device
  await pipe([['HSET', 'user:' + id, 'name', name, 'device', device, 'lastSeen', now]]);
  const token = crypto.randomBytes(24).toString('base64url');
  await pipe([['SET', 'tok:' + token, id, 'EX', 60 * 60 * 24 * 365]]);
  send(res, 200, { token, name });
});
