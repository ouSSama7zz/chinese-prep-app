"""Run before every push:  python tests/browser/check.py   (about 20 seconds; exits with 1 if something is wrong)
Checks: translations complete, exam dates the same in all 4 places, built index.html up to date, and every page of every subject
on a small phone and a computer, in each language: page errors, sideways overflow, pinyin font."""
import asyncio, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helper import *
import stamp
bad = []
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
def data():
    tr = {k: json.loads(rd(f'src/data/{k}.json')) for k in ('ar', 'fr', 'mn')}
    for f in ('data', 'data_S', 'data_R', 'data_C'):
        d = json.loads(rd(f'src/data/{f}.json'))
        for k, t in tr.items():
            m = [w['e'] for w in d['LIB'] if w['e'] not in t['w']] + [x[2] for v in d['SENT'].values() for x in v if len(x) > 2 and x[2] not in t['s']]
            if m: bad.append(f'{f}: {len(m)} meanings without {k}: {m[:3]}')
    # Reading / Comprehensive dates
    js, adm, lib, ics = rd('src/app/subj.js'), rd('admin.html'), rd('lib/exams.js'), rd('exams.ics')
    for k, name in (('R', 'Reading'), ('C', 'Comprehensive')):
        y, m, d = re.search(r"e:'%s',d:new Date\((\d+),(\d+),(\d+)\)" % name, js).groups(); iso = f'{y}-{int(m)+1:02}-{int(d):02}'
        for n, t in (('admin.html', adm), ('lib/exams.js', lib)):
            if iso not in t: bad.append(f'{name} exam is {iso} in subj.js but not in {n}')
        if iso.replace('-', '') not in ics: bad.append(f'{name} exam is {iso} in subj.js but not in exams.ics')
    # usage tracking: every page of the menu is known to the server and has a name in the admin page
    menu = set(re.findall(r'<button[^>]* data-v="([a-z]+)"', rd('index.html'))); trk = re.search(r'VIEWS = \[(.*?)\]', rd('api/track.js')).group(1); sec = re.search(r'SEC=\{(.*?)\}', adm).group(1)
    for v in sorted(menu):
        if f"'{v}'" not in trk: bad.append(f'page {v} is missing in VIEWS of api/track.js (it would be counted as plan)')
        if not re.search(r'\b%s:' % v, sec): bad.append(f'page {v} has no name in SEC of admin.html')
    before = rd('index.html'); subprocess.run([sys.executable, 'build/build.py'], cwd=ROOT, check=True, capture_output=True)
    if rd('index.html') != before: bad.append('index.html was not built from src/ (it is now: commit it)')
VIEWS = ['plan', 'learn', 'lib', 'write', 'quiz', 'speak', 'dlg', 'mock', 'weak', 'track', 'cal', 'me']
FONT = "()=>[...document.querySelectorAll('.py,.py2,.sp,.bxpy')].filter(e=>e.getClientRects().length&&!getComputedStyle(e).fontFamily.startsWith('Pinyin')).length"
async def pages():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def one(lang, dev):
            g = await page(b, dev, f"localStorage.setItem('w15-ar','{lang}');"); at = ['start']
            g.on('pageerror', lambda e: bad.append(f'page error at {at[0]}: {e}'))
            subs = await g.evaluate("[...document.querySelectorAll('#subj [data-s]')].map(x=>x.dataset.s)")
            for s in subs:
                await g.evaluate("s=>document.querySelector(`#subj [data-s=${s}]`).click()", s); await g.wait_for_timeout(500)
                for v in VIEWS:
                    if not await g.evaluate("v=>{const x=document.querySelector(`nav [data-v=${v}]`);if(!x||x.hidden)return 0;x.click();return 1}", v): continue
                    at[0] = f'{s}/{v} lang={lang} {"phone" if dev else "computer"}'; await g.wait_for_timeout(200)
                    o = await g.evaluate("document.documentElement.scrollWidth-innerWidth")
                    if o > 0: bad.append(f'{at[0]}: {o}px too wide')
                    if await g.evaluate(FONT): bad.append(f'{at[0]}: pinyin without the Pinyin font')
            print('checked', lang, 'phone' if dev else 'computer', subs)
        await asyncio.gather(*(one(l, p.devices['iPhone SE']) for l in ('0', '1', 'fr', 'mn')), one('0', None))  # at the same time: 5 browser windows
        await b.close()
if __name__ == '__main__':
    stamp.clear(); data(); d = stamp.digest(); asyncio.run(pages())
    if stamp.digest() != d: bad.append('the files changed during the check: run it again')
    if not bad: stamp.save(d)
    print('\n'.join(bad) or 'ALL OK'); sys.exit(1 if bad else 0)
