// POST /api/track  {token, ev:'open'|'view', v:<section>, s:<subject>}  ->  204
const { pipe, cmd, limited, day, body, send, route } = require('../lib/db');

const VIEWS = ['plan', 'lib', 'write', 'quiz', 'speak', 'dlg', 'mock', 'weak', 'cal'];
const SUBJ = ['L', 'S', 'R', 'C'];
const KEEP = 60 * 60 * 24 * 120; // daily stats are kept 120 days

module.exports = route(['POST'], async (req, res) => {
  const b = await body(req);
  const token = b && typeof b.token === 'string' ? b.token.slice(0, 64) : '';
  if (!token || !['open', 'view'].includes(b.ev)) return send(res, 400, { error: 'Bad request' });
  const v = VIEWS.includes(b.v) ? b.v : 'plan', s = SUBJ.includes(b.s) ? b.s : 'L';

  const id = await cmd('GET', 'tok:' + token);
  if (!id || !(await cmd('EXISTS', 'user:' + id))) return send(res, 401, { error: 'Please sign up again' });
  if (await limited('rl:trk:' + id, 600, 3600)) return send(res, 204);

  const d = day(), now = Date.now(), c = [
    ['HSET', 'user:' + id, 'lastSeen', now],
    ['SADD', 'dau:' + d, id], ['EXPIRE', 'dau:' + d, KEEP],
    ['HINCRBY', 'usec:' + id, s + ':' + v, 1],
    ['HINCRBY', 'sec:' + d, v, 1], ['EXPIRE', 'sec:' + d, KEEP],
    ['HINCRBY', 'subj:' + d, s, 1], ['EXPIRE', 'subj:' + d, KEEP],
  ];
  if (b.ev === 'open') c.push(['HINCRBY', 'user:' + id, 'opens', 1], ['HINCRBY', 'day:' + d, 'opens', 1], ['EXPIRE', 'day:' + d, KEEP], ['HINCRBY', 'tot', 'opens', 1]);
  else c.push(['HINCRBY', 'day:' + d, 'views', 1], ['EXPIRE', 'day:' + d, KEEP], ['HINCRBY', 'tot', 'views', 1]);
  await pipe(c);
  send(res, 204);
});
