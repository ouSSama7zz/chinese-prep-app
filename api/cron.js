// GET /api/cron   — started once a day by Vercel (see "crons" in vercel.json), with "Authorization: Bearer <CRON_SECRET>".
// Sends each student at most one reminder email a day.
const crypto = require('crypto');
const { rpc, send, route } = require('../lib/db');
const { setup, sendMail, cnDay, pick, compose } = require('../lib/mail');

const MAX = 280; // the free mail plan allows 300 a day
module.exports = route(['GET'], async (req, res) => {
  const s = setup(), h = x => crypto.createHash('sha256').update(String(x)).digest();
  if (!s.cron || !crypto.timingSafeEqual(h(req.headers.authorization || ''), h('Bearer ' + process.env.CRON_SECRET))) return send(res, 401, { error: 'Not allowed' });
  if (!s.on) return send(res, 200, { ok: true, paused: true, sent: 0 });
  if (!s.key || !s.from) return send(res, 200, { ok: false, error: 'BREVO_API_KEY or MAIL_FROM is not set' });
  const today = cnDay(), jobs = [];
  for (const u of (await rpc('app_mail_due', { p_today: today })) || []) { const p = pick(today, u.sent, u.active); if (p) jobs.push({ u, p }); }
  // exam reminders first, in case the daily limit is reached
  jobs.sort((a, b) => (a.p.type === 'plan') - (b.p.type === 'plan'));
  let sent = 0, failed = 0;
  const one = async ({ u, p }) => {
    if (!(await rpc('app_mail_claim', { p_id: u.id, p_kinds: p.kinds }))) return; // already sent by another run
    try { await sendMail(compose(p, u)); sent++; }
    catch (e) { failed++; console.error('mail to student', u.id, e.message); await rpc('app_mail_unclaim', { p_id: u.id, p_kinds: p.kinds }).catch(() => {}); }
  };
  const todo = jobs.slice(0, MAX);
  for (let i = 0; i < todo.length; i += 5) await Promise.all(todo.slice(i, i + 5).map(one));
  send(res, 200, { ok: true, day: today, sent, failed, waiting: jobs.length - todo.length });
});
