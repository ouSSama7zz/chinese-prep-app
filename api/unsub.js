// GET  /api/unsub?s=<student>&k=<signature>  -> page with one button      POST (same address) -> reminders off
const { rpc, route } = require('../lib/db');
const { signOk, APP } = require('../lib/mail');

const page = (res, code, h, p, form) => {
  res.statusCode = code; res.setHeader('Content-Type', 'text/html; charset=utf-8'); res.setHeader('Cache-Control', 'no-store'); res.setHeader('X-Robots-Tag', 'noindex');
  res.end(`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${h}</title><body style="font-family:Arial,sans-serif;background:#f6f1f0;color:#1d1719;padding:32px 16px"><div style="max-width:420px;margin:auto;background:#fff;border-radius:14px;padding:26px"><h1 style="font-size:21px;margin:0 0 10px">${h}</h1><p style="line-height:1.6">${p}</p>${form || ''}<p><a href="${APP}" style="color:#c8161d">Open the app</a></p></div></body></html>`);
};
module.exports = route(['GET', 'POST'], async (req, res) => {
  const q = new URL(req.url, 'http://x').searchParams, id = q.get('s') || '';
  if (!/^\d{1,12}$/.test(id) || !signOk(id, q.get('k'))) return page(res, 400, 'This link does not work', 'Open the newest reminder email and try again, or turn reminders off in the app: Dashboard → Reminders.');
  if (req.method === 'GET') return page(res, 200, 'Stop reminder emails?', 'You will no longer get exam and study reminders by email.', '<form method="post"><button style="background:#c8161d;color:#fff;border:0;border-radius:10px;padding:13px 20px;font-size:16px;font-weight:bold">Stop the emails</button></form>');
  await rpc('app_mail_off_id', { p_id: Number(id) });
  page(res, 200, 'Reminders are off', 'You can turn them on again in the app: Dashboard → Reminders.');
});
