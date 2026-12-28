// POST /api/track  {token, ev:'open'|'view', v:<section>, s:<subject>}  ->  204  (401 = log in again)
const { rpc, tokenHash, body, send, route } = require('../lib/db');

const VIEWS = ['plan', 'learn', 'lib', 'write', 'quiz', 'speak', 'dlg', 'mock', 'weak', 'track', 'cal', 'wechat', 'me']; // the data-v of every page in the menu; check.py compares them
const SUBJ = ['L', 'S', 'R', 'C', 'H1', 'H2', 'H3', 'H4'];

module.exports = route(['POST'], async (req, res) => {
  const b = await body(req);
  const token = b && typeof b.token === 'string' ? b.token.slice(0, 64) : '';
  if (!token || !['open', 'view'].includes(b.ev)) return send(res, 400, { error: 'Bad request' });
  const ok = await rpc('app_track', {
    p_token_hash: tokenHash(token), p_ev: b.ev,
    p_section: VIEWS.includes(b.v) ? b.v : 'plan', p_subject: SUBJ.includes(b.s) ? b.s : 'L',
  });
  if (!ok) return send(res, 401, { error: 'Please log in again' });
  send(res, 204);
});
