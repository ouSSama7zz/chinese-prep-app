// POST /api/feedback  {token, subject, ctx, label, rating 1-5, tags[], comment}  ->  204   (401 = log in again)
const { rpc, limited, tokenHash, body, send, route } = require('../lib/db');

const TAGS = ['audio', 'content', 'hard', 'easy', 'bug', 'confusing'];
const clean = (s, n) => String(s || '').replace(/[\u0000-\u0008\u000b-\u001f<>]/g, '').trim().slice(0, n);

module.exports = route(['POST'], async (req, res) => {
  const b = await body(req);
  const token = b && typeof b.token === 'string' ? b.token.slice(0, 64) : '';
  const rating = Math.round(Number(b && b.rating));
  const ctx = String((b && b.ctx) || '');
  if (!token || !(rating >= 1 && rating <= 5) || !/^[A-Za-z0-9:_.-]{1,60}$/.test(ctx)) return send(res, 400, { error: 'Bad request' });
  const subject = ['L', 'S', 'R', 'C', 'H1', 'H2', 'H3', 'H4'].includes(b.subject) ? b.subject : 'L';
  const tags = Array.isArray(b.tags) ? [...new Set(b.tags.filter(x => TAGS.includes(x)))] : [];
  const h = tokenHash(token);
  if (await limited('fb:' + h.slice(0, 20), 60, 3600)) return send(res, 429, { error: 'Too many messages. Try again later.' });
  const ok = await rpc('app_feedback', {
    p_token_hash: h, p_subject: subject, p_ctx: ctx, p_label: clean(b.label, 80) || ctx,
    p_rating: rating, p_tags: tags, p_comment: clean(b.comment, 500),
  });
  if (!ok) return send(res, 401, { error: 'Please log in again' });
  send(res, 204);
});
