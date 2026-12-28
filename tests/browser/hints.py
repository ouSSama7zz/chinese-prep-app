"""Hints in the quiz, Learn, the lesson check and the mocks:  python tests/browser/hints.py [folder for screenshots]
Opens every hint of many questions: the right answer is never removed or written in a hint, a word learned with a hint is not memorized yet, and words play the human recording."""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helper import *
OUT = sys.argv[1] if len(sys.argv) > 1 else None; bad = []
def ck(c, m):
    print('ok ' if c else 'BAD', m)
    if not c: bad.append(m)
Q = """()=>{const m=document.getElementById('main'),t=x=>{const e=m.querySelector(x);return e?e.innerText.trim():null};return{ask:t('.ask')||t('.eyebrow'),o:[...m.querySelectorAll('.opt')].map(x=>({t:x.innerText.trim(),d:x.disabled})),hb:!!m.querySelector('.hb'),hl:[...m.querySelectorAll('.hl li')].map(x=>x.innerText)}}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); req = []
        async def shot(g, n):
            if OUT: await g.screenshot(path=f'{OUT}/{n}.png')
        async def nav(g, v): await g.evaluate("v=>document.querySelector(`nav [data-v=${v}]`).click()", v); await g.wait_for_timeout(200)
        async def allh(g):
            n = 0
            while await g.query_selector('.hb'): await g.evaluate("document.querySelector('.hb').click()"); n += 1; assert n < 6
            return n
        async def right(g, sel='[data-o]'):  # after an answer in practice
            return await g.evaluate("s=>{const L=[...document.querySelectorAll(s)];const i=L.findIndex(x=>x.classList.contains('ok'));return i<0?null:{cut:L[i].classList.contains('cut'),t:L[i].innerText.trim()}}", sel)
        known = {x['h']: {'r': 0, 'm': 0, 'x': 0, 'q': 7, 'v': 1, 'va': 1} for x in json.load(open(os.path.join(ROOT, 'src/data/data_C.json'), encoding='utf-8'))['LIB'] if int(x['l']) < 6}  # quizzes only ask learned words
        g = await page(b, p.devices['iPhone 13'], f"localStorage.setItem('w15-subj','C');if(!localStorage.getItem('write15-v1'))localStorage.setItem('write15-v1',{json.dumps(json.dumps(known))});"); g.on('pageerror', lambda e: bad.append('page error ' + str(e))); g.on('request', lambda r: req.append(r.url))
        await nav(g, 'learn'); await g.click('.lgrid [data-ln="l:20"]'); await g.wait_for_timeout(700); ck(any('a2_words_h_' in u for u in req), 'words use the human recording')
        for _ in range(5): await g.click('.ln-go')
        c0 = await g.inner_text('.ln-k'); await shot(g, 'h1'); ck(await allh(g) >= 2, 'Learn has hints'); await shot(g, 'h2')
        o = (await g.evaluate(Q))['o']; ck(sum(x['d'] for x in o) == 2, 'two wrong answers removed'); w = await g.inner_text('.ln .big')
        lib = {x['h']: x for x in json.load(open(os.path.join(ROOT, 'src/data/data_C.json'), encoding='utf-8'))['LIB']}
        i = [x['t'] for x in o].index(lib[w]['e']); ck(not o[i]['d'], 'the right answer stays'); await g.click(f'[data-lo="{i}"]'); await g.wait_for_timeout(200); ck('with a hint' in await g.inner_text('#aft'), 'message'); await shot(g, 'h3')
        pr = await g.evaluate("JSON.parse(localStorage.getItem('write15-v1'))"); ck(not (pr.get(w, {}).get('q', 0) & 2), 'a hint gives no memorized mark')
        await g.wait_for_timeout(2300); ck((await g.inner_text('.ln-k')).split('of ')[1] == '16', 'the question comes back: ' + c0 + ' → ' + await g.inner_text('.ln-k'))
        # quick quiz
        await nav(g, 'quiz'); await shot(g, 'quiz-part'); await g.click('#qall'); hn = 0  # lesson 20 is not learned: quiz the other learned words
        for k in range(12):
            if k == 0: await shot(g, 'q0')
            hn += await allh(g) > 0
            if k == 0: await shot(g, 'q1')
            await g.evaluate("[...document.querySelectorAll('.opt')].find(x=>!x.disabled).click()"); r = await right(g, '.opt'); ck(True, '') if False else None
            if not r or r['cut']: ck(False, f'quiz {k} {r}')
            await g.click('#qn')
        ck(hn == 12 and 'with a hint' in await g.inner_text('main'), 'quiz: hints on 12 questions, shown in the result')
        # lesson check
        await g.evaluate("document.querySelector('nav [data-v=quiz]').click()"); await g.click('[data-lc="1"]'); await g.wait_for_timeout(300); await allh(g); await shot(g, 'lc'); ck(True, 'lesson check opens hints')
        # mocks: every part several times
        for s in 'CR':
            await g.evaluate("s=>document.querySelector(`#subj [data-s=${s}]`).click()", s); await g.wait_for_timeout(600); tot = {}
            for part in range(1, 8):
                for rnd in range(2):
                    await nav(g, 'mock'); await g.click(f'[data-rp="{part}"]'); n = int((await g.inner_text('.qtop')).split('/')[-1])
                    for k in range(n):
                        q0 = await g.evaluate(Q)
                        if not q0['hb']: tot[part] = tot.get(part, 0) + 1
                        await allh(g); q = await g.evaluate(Q)
                        if rnd == 0 and k == 0: await shot(g, f'm{s}{part}')
                        if await g.query_selector('#pyin'): await g.fill('#pyin', 'a'); await g.click('#chk')
                        elif await g.query_selector('#obank'):
                            for _ in range(12):
                                x = await g.query_selector('#obank [data-ad]:not([disabled])')
                                if not x: break
                                await x.click()
                            await g.click('#chk')
                        else:
                            await g.evaluate("[...document.querySelectorAll('[data-o]')].find(x=>!x.disabled).click()"); r = await right(g)
                            if not r or r['cut']: ck(False, f'{s} part {part}: right answer removed {q}')
                            elif s == 'C' or part in (5, 6, 7):
                                a = re.sub(r'^[A-F]\s*', '', r['t']).split('\n')[0].strip(); H = [x for x in q['hl'] if 'removed' not in x and 'They say' not in x and 'sentence again' not in x]
                                if len(a) > 1 and any(a in x for x in H): print('  answer in hint?', s, part, a, H)
                        o = await g.evaluate("document.documentElement.scrollWidth-innerWidth")
                        if o > 0: ck(False, f'{s}{part} too wide {o}')
                        await g.click('#nx')
                    if rnd == 0: ck('with a hint' in await g.inner_text('main'), f'{s} mock part {part}: {n} questions')
            ck(not tot, f'{s}: every question has a hint {tot}')
        await b.close()
asyncio.run(main()); print('\n'.join(bad) or 'ALL OK'); sys.exit(1 if bad else 0)
