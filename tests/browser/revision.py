"""Quick revision (Learn → Revise all words): the list, hide, tap to see, hard words, filters:  python tests/browser/revision.py [folder for screenshots]"""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helper import *
OUT = sys.argv[1] if len(sys.argv) > 1 else None; bad = []
D = {s: [w for w in json.load(open(os.path.join(ROOT, f'src/data/data_{s}.json'), encoding='utf-8'))['LIB'] if w.get('c') != 'ex'] for s in 'SRC'}
def ck(c, m):
    print('ok ' if c else 'BAD', m)
    if not c: bad.append(m)
HID = "k=>{const e=document.querySelector('.rv-b '+k);return getComputedStyle(e).color=='rgba(0, 0, 0, 0)'}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, dev, js in (('se', p.devices['iPhone SE'], ''), ('p13', p.devices['iPhone 13'], "localStorage.setItem('w15-theme','dark');"), ('pc', None, '')):
            g = await page(b, dev, js + "localStorage.setItem('w15-subj','C');", '2026-12-29T13:45:00+08:00'); g.on('pageerror', lambda e: bad.append('page error ' + str(e)))
            async def shot(n):
                if OUT: await g.screenshot(path=f'{OUT}/{name}-{n}.png')
                o = await g.evaluate("document.documentElement.scrollWidth-innerWidth"); ck(o <= 0, f'{name} {n}: width')
            nav = lambda v: g.evaluate("v=>document.querySelector(`nav [data-v=${v}]`).click()", v)
            await nav('learn'); await shot('home'); await g.click('[data-ln=rv]')
            rows = await g.evaluate("[...document.querySelectorAll('.rv-b')].map(x=>[...x.children].map(y=>y.textContent))"); ck(rows == [[w['h'], w['p'], w['e']] for w in sorted(D['C'], key=lambda w: int(w['l']))], f'{name}: {len(rows)} words with hanzi, pinyin, English'); await shot('list')
            await g.click('[data-rvh=p]'); await g.click('[data-rvh=e]'); ck(await g.evaluate(HID, '.py2') and await g.evaluate(HID, '.we') and not await g.evaluate(HID, '.zh'), 'pinyin and English hidden'); await g.click('.rv-b'); ck(not await g.evaluate(HID, '.py2') and not await g.evaluate(HID, '.we'), 'tap shows them'); await shot('hidden')
            await g.click('[data-rvh=h]'); ck(await g.evaluate(HID, '.zh') and await g.evaluate(HID, '.py2') and not await g.evaluate(HID, '.we'), 'never all three hidden')
            await g.evaluate("window.scrollTo(0,3000)"); await g.wait_for_timeout(200); y = await g.evaluate("document.querySelector('.rv-bar').getBoundingClientRect().top"); ck(-1 <= y <= 60, f'the hide buttons stay on the screen ({y})'); await shot('scroll')
            hs = await g.evaluate("[...document.querySelectorAll('.rv-s')].slice(20,23).map(x=>{x.click();return x.dataset.rvs})"); await g.select_option('#rvf', 'hard'); ck(await g.evaluate("[...document.querySelectorAll('.rv-s')].map(x=>x.dataset.rvs)") == hs, 'hard words'); await shot('hard')
            await g.select_option('#rvf', 'v2'); ck(await g.locator('.rv-w').count() == sum(int(w['l']) > 15 for w in D['C']), 'HSK 2'); await g.select_option('#rvf', 'l6'); ck(await g.locator('.rv-w').count() == 12, 'one lesson')
            P = await g.evaluate("JSON.parse(localStorage.getItem('write15-v1')||'{}')"); ck(not any(v.get('v') or v.get('t') for k, v in P.items() if k[0] != '#' and isinstance(v, dict)), 'nothing marked as learned')
            await g.click('[data-ln=home]'); ck(await g.locator('.ln-grid').count() == 1, 'back to the lessons'); await g.click('[data-ln=rv]'); await nav('learn'); ck(await g.locator('.ln-grid').count() == 1, 'the Learn tab goes home')
            await g.click('.lgrid [data-ln="l:6"]'); ck('New word' in await g.inner_text('.ln-k'), 'lessons still open')
            for s in 'RS':
                await g.evaluate("s=>document.querySelector(`#subj [data-s=${s}]`).click()", s); await g.wait_for_timeout(500); await g.clock.run_for(500); await nav('learn'); await g.click('[data-ln=rv]'); n = await g.locator('.rv-w').count(); ck(n >= len({w['h'] for w in D[s]}), f'{s}: {n} words')
        await b.close()
asyncio.run(main()); print('\n'.join(bad) or 'ALL OK'); sys.exit(1 if bad else 0)
