"""Learn, lesson check and Writing section, used like a student:  python tests/browser/learn.py [folder for screenshots]
Answers from the word lists, also gives wrong answers, checks what is saved, the plan ticks, the resume and that no revision step asks for handwriting."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helper import *
OUT = sys.argv[1] if len(sys.argv) > 1 else None; bad = []
D = {s: json.load(open(os.path.join(ROOT, f'src/data/data_{s}.json'), encoding='utf-8'))['LIB'] for s in 'SRC'}
P = "JSON.parse(localStorage.getItem('write15-v1')||'{}')"
def ck(c, m):
    print('ok ' if c else 'BAD', m)
    if not c: bad.append(m)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def shot(g, n, full=False):
            if OUT: await g.screenshot(path=f'{OUT}/{n}.png', full_page=full)
        async def sub(g, s): await g.evaluate("s=>document.querySelector(`#subj [data-s=${s}]`).click()", s); await g.wait_for_timeout(500)
        async def nav(g, v): await g.evaluate("v=>document.querySelector(`nav [data-v=${v}]`).click()", v); await g.wait_for_timeout(250)
        async def wide(g, n):
            o = await g.evaluate("document.documentElement.scrollWidth-innerWidth")
            if o > 0: ck(False, f'{n}: {o}px too wide')
        async def learn(g, s, wrong=0, stop=False):
            """run the open Learn session; the first `wrong` questions are answered wrong"""
            by = {w['h']: w for w in D[s]}; py = {}; [py.setdefault(w['p'], w) for w in D[s]]; q = seen = 0; asked = set()
            for _ in range(900):
                st = await g.evaluate("()=>{const m=document.getElementById('main'),t=x=>{const e=m.querySelector(x);return e?e.textContent.trim():null};return{ask:t('.ask'),big:t('.ln .big'),say:(m.querySelector('.ln-say [data-say]')||{dataset:{}}).dataset.say,o:[...m.querySelectorAll('[data-lo].opt')].map(x=>x.textContent),dis:!!m.querySelector('.opt:disabled'),go:t('.ln-go'),h2:t('h2'),k:t('.ln-k')}}")
                if not st['ask']:
                    if st['go'] and 'learned' not in (st['h2'] or ''):
                        if stop and 'words done' in (st['h2'] or ''): return q, seen, st['h2'], asked
                        seen += (st['k'] or '').startswith('New word'); await g.click('.ln-go'); continue
                    return q, seen, st['h2'], asked
                if st['dis']:
                    if st['go']: await g.click('.ln-go')
                    else: await g.wait_for_timeout(120)
                    continue
                w = by[st['say'] if 'Listen' in st['ask'] else st['big']]; asked.add(w['h'])
                right = w['h'] if 'Listen' in st['ask'] else w['e'] if 'mean' in st['ask'] else w['p']
                e = [x.split(' · ')[0] if 'mean' in st['ask'] else x for x in st['o']]
                if right not in e or len(set(e)) != 4: ck(False, f"options {w['h']} {e}"); return q, seen, 'stop', asked
                if 'Listen' in st['ask'] and sum(by[h]['p'] == w['p'] for h in e) > 1: ck(False, f'homophones {e}')
                i = e.index(right)
                if wrong > 0: i = (i + 1) % 4; wrong -= 1
                await g.click(f'[data-lo="{i}"]'); q += 1
        # ---- Comprehensive on a phone, today
        g = await page(b, p.devices[os.environ.get('DEV','iPhone SE')], "localStorage.setItem('w15-subj','C');", '2026-12-27T10:00:00+08:00'); g.on('pageerror', lambda e: bad.append('page error ' + str(e)))
        async def fast():
            while True:
                try: await g.clock.run_for(400)
                except Exception: return
                await asyncio.sleep(.02)
        t = asyncio.create_task(fast())
        for s in 'SCR':
            await sub(g, s); await nav(g, 'plan'); x = await g.inner_text('.days'); y = await g.inner_text('main')
            ck('write' not in (x + await g.evaluate("(document.querySelector('.pextra')||{}).textContent||''")).lower().replace('write the pinyin', '') and 'learn the' in await g.evaluate("document.getElementById('main').textContent"), f'{s} plan: no writing step'); ck('written' not in y, f'{s} plan: no "written"')
        await sub(g, 'C'); await nav(g, 'plan'); await shot(g, 'plan', True)
        await nav(g, 'learn'); await wide(g, 'learn home'); await shot(g, 'learn-home', True)
        await g.click('[data-ln="l:2"]'); await g.wait_for_timeout(200); await wide(g, 'see'); await shot(g, 'see')
        q, n, h, a = await learn(g, 'C', wrong=2); W2 = [w['h'] for w in D['C'] if str(w['l']) == '2']
        ck(q == 3 * len(W2) + 2 and n == len(W2), f'lesson 2: {q} questions, {n} cards, "{h}"'); await wide(g, 'done'); await shot(g, 'done', True)
        S = await g.evaluate(P); ck(all(S[x].get('v') and S[x]['q'] == 7 and not S[x]['r'] for x in W2), 'lesson 2 memorized, nothing written'); await nav(g, 'plan'); await g.click('.day.today [data-go="learn:16"]'); await learn(g, 'C'); S = await g.evaluate(P); ck('lib:16' in S.get('#ptC', {}), "today's plan step is ticked after learning")
        # stop after the first group, come back later
        await nav(g, 'learn'); await g.click('[data-ln="l:6"]'); r = await learn(g, 'C', stop=True); await shot(g, 'mid', True)
        await g.reload(); await g.wait_for_timeout(1500); await nav(g, 'learn'); ck('5/12 memorized' in await g.inner_text('[data-ln="l:6"].lcard'), 'progress kept after a reload')
        await g.click('.lgrid [data-ln="l:6"]'); r2 = await learn(g, 'C'); ck(not (r[3] & r2[3]) and len(r[3] | r2[3]) == 12, f'continues with the other words ({len(r[3])}+{len(r2[3])})')
        # lesson check, one word wrong, stop and continue
        await nav(g, 'quiz'); await wide(g, 'quiz'); await shot(g, 'quiz-home', True); await g.click('[data-lc="6"]'); by = {w['h']: w for w in D['C']}
        async def check(s, stop=99, wrong=0):
            by = {w['h']: w for w in D[s]}; done = 0; cur = None
            for _ in range(2000):
                st = await g.evaluate("()=>{const m=document.getElementById('main'),t=x=>{const e=m.querySelector(x);return e?e.textContent.trim():null};return{ask:t('.ask'),big:t('.big'),n:t('.ln-top span'),say:(m.querySelector('.ln-say [data-say]')||{dataset:{}}).dataset.say,o:[...m.querySelectorAll('.opt')].map(x=>x.textContent),dis:!!m.querySelector('.opt:disabled'),nx:!!document.getElementById('nx'),sc:t('.score')}}")
                if st['sc']: return st['sc']
                if st['dis'] or st['nx']:
                    if st['nx']:
                        done = int(st['n'].split('word ')[1].split('/')[0])
                        if done >= stop: return done
                        await g.evaluate("document.getElementById('nx')&&document.getElementById('nx').click()")
                    else: await g.wait_for_timeout(60)
                    continue
                w = by[st['say'] if 'Listen' in st['ask'] else st['big']]
                if 'Type' in st['ask']:
                    await g.fill('#pin', w['p'] if not wrong else 'hao3'); wrong = max(0, wrong - 1); await g.press('#pin', 'Enter'); continue
                e = [x.split(' · ')[0] if 'mean' in st['ask'] else x for x in st['o']]; right = w['h'] if 'Listen' in st['ask'] else w['e'] if 'mean' in st['ask'] else w['p']; i = e.index(right)
                if wrong: i = (i + 1) % 4; wrong -= 1
                await g.evaluate("i=>document.querySelector(`[data-lo='${i}']`).click()", i)
        await g.wait_for_timeout(200); await wide(g, 'check'); await shot(g, 'check1'); await check('C', 4, 1); await shot(g, 'check-after')
        await nav(g, 'plan'); await g.evaluate("window.dispatchEvent(new Event('pagehide'))"); await g.reload(); await g.wait_for_timeout(1500); await nav(g, 'quiz'); await g.click('[data-lc="6"]'); ck('word 5 of 12' in await g.inner_text('main'), 'check continues at word 5'); await g.click('#lcgo')
        sc = await check('C'); ck(sc == '11/12', f'check result {sc}'); await wide(g, 'check end'); await shot(g, 'check-end', True); S = await g.evaluate(P); ck('lc:6' in S['#ptC'], 'check ticks the plan')
        W6 = [w['h'] for w in D['C'] if str(w['l']) == '6']; ck(sum(not S[h].get('v') for h in W6) == 1, 'the wrong word went back to Learn'); await g.click('#fix'); await g.wait_for_timeout(200); q, n, h, a = await learn(g, 'C'); ck(q == 3, f'missed word learned again: {q} questions')
        # quick quiz
        await nav(g, 'quiz'); await g.click('#go')
        for _ in range(12): await g.click('.opt'); await g.click('#qn')
        ck('Quiz finished' in await g.inner_text('main') and 'rite' not in (await g.inner_text('main')).replace('Writing', ''), 'quiz: 12 questions, no writing')
        # Reading: type the pinyin
        await sub(g, 'R'); await nav(g, 'quiz'); await g.click('[data-lc="1"]'); await g.wait_for_timeout(200); ck('first' in await g.inner_text('main h2'), 'Reading check: Learn comes first'); await g.click('#lcl'); await learn(g, 'R'); await g.click('[data-ln="lc:1"]'); await g.wait_for_timeout(200); await wide(g, 'R check'); await shot(g, 'r-check'); sc = await check('R', wrong=1); ck(sc == '12/13', f'Reading check {sc}')
        # Writing section
        for s in 'CRS':
            await sub(g, s); await nav(g, 'write'); await wide(g, 'writing ' + s)
        await sub(g, 'C'); await nav(g, 'write'); await g.wait_for_timeout(300); await shot(g, 'writing', True); await g.click('[data-wh="p:1"].btn.sm'); await g.wait_for_timeout(500); ck(await g.evaluate("!!document.querySelector('#bx svg')&&!!document.querySelector('[data-wback]')"), 'writing practice opens'); await wide(g, 'practice'); await shot(g, 'practice')
        await g.click('[data-wback]'); await g.click('[data-wh="t:1"]'); await g.wait_for_timeout(500); await wide(g, 'writing test'); await shot(g, 'wtest'); n = 0
        while await g.query_selector('#idk'): await g.click('#idk'); await g.wait_for_timeout(100); await g.click('#nx'); await g.wait_for_timeout(150); n += 1
        ck('0/6' in await g.inner_text('main') and n == 6, 'writing test finishes'); await shot(g, 'wtest-end', True); S = await g.evaluate(P); ck(S['#wtC1']['last'] == 0 and '#lcC1' not in S, 'writing test score kept apart'); await g.click('#fix'); await g.wait_for_timeout(300); ck('To write again' in await g.inner_text('.wback'), 'missed words → writing practice')
        await nav(g, 'write'); await g.click('[data-wh^="k:"]'); await g.wait_for_timeout(300); ck(await g.evaluate("!!document.querySelector('#bx svg')"), 'writing by topic')
        await nav(g, 'track'); await wide(g, 'tracker'); await shot(g, 'tracker'); await nav(g, 'weak'); ck('×1' not in await g.inner_text('main'), 'weak areas: no writing'); await nav(g, 'lib'); await shot(g, 'library')
        t.cancel()
        # old student: words written ×10 stay memorized; an old plan step of writing is dropped
        old = {h: {'r': 10, 'm': 0, 'x': 0} for h in W6} | {'#pdC': {'day': '2026-12-27', 'b': 240, 'ids': ['write:6', 'lib:7'], 'base': {}}}
        g = await page(b, None, f"if(!localStorage.getItem('write15-v1')){{localStorage.setItem('w15-subj','C');localStorage.setItem('write15-v1',{json.dumps(json.dumps(old))});localStorage.setItem('w15-pstep',JSON.stringify({{s:'C',pk:'write:6',go:'write:6',t:'x'}}))}}", '2026-12-27T10:00:00+08:00'); g.on('pageerror', lambda e: bad.append('page error ' + str(e)))
        S = await g.evaluate(P); ck(all(S[h].get('v') for h in W6), 'old written words count as memorized'); ck('Memorized 12 of' in await g.inner_text('#mtxt'), await g.inner_text('#mtxt')); ck('write' not in (await g.inner_text('.days')).lower(), "today's list made again"); await shot(g, 'pc-plan')
        for v in ('learn', 'write', 'track', 'quiz'): await nav(g, v); await g.clock.run_for(500); await shot(g, 'pc-' + v)
        await nav(g, 'learn'); await g.click('.lgrid [data-ln="l:7"]'); await g.clock.run_for(300); await shot(g, 'pc-see')
        await b.close()
asyncio.run(main()); print('\n'.join(bad) or 'ALL OK'); sys.exit(1 if bad else 0)
