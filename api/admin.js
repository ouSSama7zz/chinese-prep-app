// GET    /api/admin           (header x-admin-key)  -> dashboard data
// DELETE /api/admin?id=12     (header x-admin-key)  -> removes one student and all their data
const crypto = require('crypto');
const { rpc, limited, hits, ipKey, send, route } = require('../lib/db');

function keyOk(req) {
  const want = process.env.ADMIN_KEY || '';
  if (want.length < 12) return null; // not configured
  const h = s => crypto.createHash('sha256').update(String(s)).digest();
  return crypto.timingSafeEqual(h(req.headers['x-admin-key'] || ''), h(want));
}

module.exports = route(['GET', 'DELETE'], async (req, res) => {
  const ok = keyOk(req);
  if (ok === null) return send(res, 503, { error: 'ADMIN_KEY is not set on the server (min. 12 characters).' });
  const fails = 'admfail:' + ipKey(req);
  if ((await hits(fails, 900)) >= 10) return send(res, 429, { error: 'Too many wrong passwords. Wait 15 minutes.' });
  if (!ok) { await limited(fails, 10, 900); return send(res, 401, { error: 'Wrong admin password' }); }

  if (req.method === 'DELETE') {
    const id = new URL(req.url, 'http://x').searchParams.get('id') || '';
    if (!/^\d{1,12}$/.test(id)) return send(res, 400, { error: 'Bad id' });
    await rpc('app_delete_student', { p_id: Number(id) });
    return send(res, 200, { ok: true });
  }
  send(res, 200, await rpc('app_admin_stats', { p_days: 30 }));
});
