// GET    /api/admin            (header x-admin-key)  -> users + daily stats
// DELETE /api/admin?id=u12     (header x-admin-key)  -> removes one person and their data
const crypto = require('crypto');
const { pipe, cmd, hash, limited, day, ipKey, send, route } = require('../lib/db');

function keyOk(req) {
  const want = process.env.ADMIN_KEY || '';
  const got = String(req.headers['x-admin-key'] || '');
  if (want.length < 12) return null; // not configured
  const a = crypto.createHash('sha256').update(got).digest(), b = crypto.createHash('sha256').update(want).digest();
  return crypto.timingSafeEqual(a, b);
}

module.exports = route(['GET', 'DELETE'], async (req, res) => {
  const ok = keyOk(req);
  if (ok === null) return send(res, 503, { error: 'ADMIN_KEY is not set on the server (min. 12 characters).' });
  const rl = 'rl:adm:' + ipKey(req);
  if (!ok) {
    await limited(rl, 10, 900);
    return send(res, 401, { error: 'Wrong admin password' });
  }
  if (Number(await cmd('GET', rl)) > 10) return send(res, 429, { error: 'Too many wrong passwords. Wait 15 minutes.' });

  if (req.method === 'DELETE') {
    const id = new URL(req.url, 'http://x').searchParams.get('id') || '';
    if (!/^u\d{1,9}$/.test(id)) return send(res, 400, { error: 'Bad id' });
    const u = hash(await cmd('HGETALL', 'user:' + id));
    const c = [['DEL', 'user:' + id, 'usec:' + id], ['ZREM', 'users', id]];
    if (u.wechat) c.push(['DEL', 'wx:' + u.wechat.toLowerCase()]);
    await pipe(c);
    return send(res, 200, { ok: true });
  }

  const ids = await cmd('ZRANGE', 'users', 0, -1);
  const users = [];
  if (ids.length) {
    const r = await pipe(ids.flatMap(id => [['HGETALL', 'user:' + id], ['HGETALL', 'usec:' + id]]));
    ids.forEach((id, i) => {
      const u = hash(r[2 * i]), sec = hash(r[2 * i + 1]);
      if (!u.name) return;
      const use = Object.fromEntries(Object.entries(sec).map(([k, v]) => [k, +v]));
      users.push({ id, name: u.name, wechat: u.wechat, device: u.device || '', created: +u.created, lastSeen: +u.lastSeen, opens: +u.opens || 0, use });
    });
  }
  const days = [];
  for (let i = 29; i >= 0; i--) days.push(day(Date.now() - i * 864e5));
  const r = await pipe(days.flatMap(d => [['SCARD', 'dau:' + d], ['HGETALL', 'day:' + d], ['HGETALL', 'sec:' + d], ['HGETALL', 'subj:' + d]]).concat([['HGETALL', 'tot']]));
  const num = o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, +v]));
  const daily = days.map((d, i) => ({ d, active: r[4 * i], ...num(hash(r[4 * i + 1])), sec: num(hash(r[4 * i + 2])), subj: num(hash(r[4 * i + 3])) }));
  send(res, 200, { now: Date.now(), today: day(), users, daily, total: num(hash(r[r.length - 1])) });
});
