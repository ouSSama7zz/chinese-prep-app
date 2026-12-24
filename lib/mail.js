// Emails: address check, sending (Brevo HTTP API, no npm package), reminder texts, unsubscribe links.
// Env vars: BREVO_API_KEY, MAIL_FROM (the sender verified in Brevo), CRON_SECRET (protects /api/cron and signs unsubscribe links).
const crypto = require('crypto');
const EXAMS = require('./exams');

// Reminder emails are PAUSED (owner's request, 24 Dec 2026). To turn on: see "Reminder emails: on/off" in CLAUDE.md.
const MAIL_ON = false;

const APP = 'https://chinese-prep-app.vercel.app';
const EMAIL_RE = /^[a-z0-9](?:[a-z0-9._%+-]{0,62}[a-z0-9])?@(gmail|outlook)\.com$/;
const cleanEmail = s => String(s || '').trim().toLowerCase();
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');

const setup = () => ({ on: MAIL_ON, key: !!process.env.BREVO_API_KEY, from: !!process.env.MAIL_FROM, cron: (process.env.CRON_SECRET || '').length >= 16 });

const sign = id => crypto.createHmac('sha256', process.env.CRON_SECRET || '').update('unsub:' + id).digest('hex').slice(0, 32);
function signOk(id, k) {
  if ((process.env.CRON_SECRET || '').length < 16) return false;
  const a = Buffer.from(sign(id)), b = Buffer.from(String(k || ''));
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

async function sendMail({ to, name, subject, text, html, unsub }) {
  const ctl = new AbortController(), tm = setTimeout(() => ctl.abort(), 10000);
  try {
    const r = await fetch(process.env.MAIL_API_URL || 'https://api.brevo.com/v3/smtp/email', {
      method: 'POST', signal: ctl.signal,
      headers: { 'api-key': process.env.BREVO_API_KEY || '', 'Content-Type': 'application/json', accept: 'application/json' },
      body: JSON.stringify({
        sender: { name: 'My-Laoshi · 中文 Exam prep', email: process.env.MAIL_FROM }, to: [{ email: to, name: name || undefined }],
        subject, textContent: text, htmlContent: html, headers: unsub ? { 'List-Unsubscribe': `<${unsub}>` } : undefined,
      }),
    });
    if (!r.ok) { const t = (await r.text()).slice(0, 200); throw Object.assign(new Error(`Mail service: HTTP ${r.status} ${t}`), { status: r.status }); }
  } finally { clearTimeout(tm); }
}

// ---- dates (China time) ----
const cnDay = (t = Date.now()) => new Date(t + 8 * 36e5).toISOString().slice(0, 10);
const daysTo = (d, today) => Math.round((Date.parse(d) - Date.parse(today)) / 864e5);
const dayName = d => new Date(d + 'T00:00:00Z').toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' });
const inDays = n => n === 0 ? 'today' : n === 1 ? 'tomorrow' : `in ${n} days`;

/* What to send to one student today.  sent = kinds already sent, active = opened the app yesterday or today.
   - 4 days before an exam (or as soon as possible after that) and 1 day before: exam reminder
   - otherwise, if the student did not open the app since yesterday: a plan reminder, at most every 2 days */
function pick(today, sent, active) {
  const up = EXAMS.map(e => ({ ...e, left: daysTo(e.d, today) })).filter(e => e.left >= 0).sort((a, b) => a.left - b.left);
  const has = new Set(sent || []), due = [];
  for (const e of up) {
    const id = e.k + ':' + e.d;
    if (e.left === 1 && !has.has('exam1:' + id)) due.push({ kind: 'exam1:' + id, e });
    else if (e.left >= 2 && e.left <= 4 && !has.has('exam4:' + id)) due.push({ kind: 'exam4:' + id, e });
  }
  if (due.length) return { type: 'exam', kinds: due.map(x => x.kind), exams: due.map(x => x.e), up };
  const yesterday = cnDay(Date.parse(today) - 864e5 - 8 * 36e5 + 1);
  if (!active && up.some(e => e.plan && e.left > 0) && !up.some(e => e.left === 0) && !has.has('plan:' + yesterday) && !has.has('plan:' + today)) return { type: 'plan', kinds: ['plan:' + today], exams: [], up };
  return null;
}

function compose(p, u) {
  const first = String(u.name || '').split(' ')[0] || 'there', unsub = `${APP}/api/unsub?s=${u.id}&k=${sign(u.id)}`;
  const near = p.exams[0] || p.up.find(e => e.plan) || p.up[0], more = p.exams.length > 1;
  const subject = p.type === 'exam'
    ? (more ? `Exam reminder: ${p.exams.map(e => `${e.n.split(':')[0]} ${inDays(e.left)}`).join(', ')}` : `${near.n} exam ${inDays(near.left)} (${dayName(near.d)})`)
    : `Your Chinese plan is waiting: ${near.n} exam ${inDays(near.left)}`;
  const lead = p.type === 'exam'
    ? (p.exams.some(e => e.plan) ? 'Open the app today and follow your plan. It starts from today and puts the most important things first.' : 'Take some time today to review your class notes.')
    : 'You did not study in the app yesterday. No problem: your plan was arranged again from today, with the most important things first. Even 30 minutes helps.';
  const list = (p.type === 'exam' ? p.exams : p.up.slice(0, 3));
  const text = `Hi ${first},\n\n${list.map(e => `- ${e.n} (${e.zh}): ${dayName(e.d)}, ${inDays(e.left)}`).join('\n')}\n\n${lead}\n\nOpen the app: ${APP}\n\n加油！(Jiāyóu!)\n\nMy-Laoshi, the exam app of your class at JUFE\nStop these emails: ${unsub}\n`;
  const html = `<div style="background:#f6f1f0;padding:24px 12px;font-family:Arial,'Microsoft YaHei',sans-serif;color:#1d1719"><div style="max-width:520px;margin:auto;background:#fff;border-radius:14px;overflow:hidden">
<div style="background:#c8161d;color:#fff;padding:18px 24px;font-size:18px;font-weight:bold">My-Laoshi · 我的老师</div>
<div style="padding:24px"><p style="margin:0 0 14px;font-size:16px">Hi ${esc(first)},</p>
${list.map(e => `<div style="border:1px solid #ecdcdc;border-radius:10px;padding:12px 14px;margin:0 0 10px"><b style="font-size:16px">${esc(e.n)}</b> <span style="color:#6b6264">${esc(e.zh)}</span><br><span>${dayName(e.d)} · <b style="color:#c8161d">${inDays(e.left)}</b></span></div>`).join('\n')}
<p style="margin:16px 0;font-size:15px;line-height:1.6">${esc(lead)}</p>
<p style="margin:20px 0"><a href="${APP}" style="background:#c8161d;color:#fff;text-decoration:none;padding:13px 22px;border-radius:10px;font-weight:bold;display:inline-block">Open my plan</a></p>
<p style="margin:0;font-size:15px">加油！</p></div>
<div style="padding:14px 24px;border-top:1px solid #ecdcdc;font-size:12px;color:#6b6264">You get this because you use the exam app of your class at JUFE. <a href="${unsub}" style="color:#6b6264">Stop these emails</a></div></div></div>`;
  return { to: u.email, name: u.name, subject, text, html, unsub };
}

module.exports = { MAIL_ON, APP, EMAIL_RE, cleanEmail, setup, signOk, sign, sendMail, cnDay, pick, compose, esc };
