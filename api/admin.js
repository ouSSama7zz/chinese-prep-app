// GET    /api/admin           (header x-admin-key)  -> dashboard data
// DELETE /api/admin?id=12     (header x-admin-key)  -> removes one student and all their data
// POST   /api/admin  {test:email} -> sends a test email    {clearMail:id} -> the student can enter a new email
const crypto = require('crypto');
const { rpc, limited, hits, ipKey, body, send, route } = require('../lib/db');
const mail = require('../lib/mail');

function keyOk(req) {
  const want = process.env.ADMIN_KEY || '';
  if (want.length < 12) return null; // not configured
  const h = s => crypto.createHash('sha256').update(String(s)).digest();
  return crypto.timingSafeEqual(h(req.headers['x-admin-key'] || ''), h(want));
}

module.exports = route(['GET', 'DELETE', 'POST'], async (req, res) => {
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
  if (req.method === 'POST') {
    const b = await body(req) || {};
    if (b.clearMail != null) {
      if (!/^\d{1,12}$/.test(String(b.clearMail))) return send(res, 400, { error: 'Bad id' });
      await rpc('app_admin_clear_email', { p_id: Number(b.clearMail) });
      return send(res, 200, { ok: true });
    }
    const to = mail.cleanEmail(b.test), s = mail.setup();
    if (!mail.EMAIL_RE.test(to)) return send(res, 400, { error: 'Use a Gmail or Outlook address.' });
    if (!s.on) return send(res, 400, { error: 'Reminder emails are paused.' });
    if (!s.key || !s.from || !s.cron) return send(res, 400, { error: 'First add BREVO_API_KEY, MAIL_FROM and CRON_SECRET in Vercel, then redeploy.' });
    const today = mail.cnDay(), p = mail.pick(today, [], false) || { type: 'plan', kinds: [], exams: [], up: [] };
    if (!p.up.length) return send(res, 400, { error: 'No exams left, so there is no reminder to test.' });
    try { await mail.sendMail(mail.compose(p, { id: 0, name: 'Test', email: to })); }
    catch (e) { console.error(e); return send(res, 502, { error: e.message.slice(0, 220) }); }
    return send(res, 200, { ok: true });
  }
  const d = await rpc('app_admin_stats', { p_days: 30 });
  send(res, 200, { ...d, mailSetup: mail.setup() });
});
