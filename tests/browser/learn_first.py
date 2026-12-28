"""Every word is in Learn before a quiz or a lesson check asks it:  python tests/browser/learn_first.py [folder for screenshots]
New student, a student with words from other subjects, words that were only written, and progress from older versions."""
import asyncio, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helper import *
OUT = sys.argv[1] if len(sys.argv) > 1 else None; bad = []
F = {'L': 'src/data/data.json', 'S': 'src/data/data_S.json', 'R': 'src/data/data_R.json', 'C': 'src/data/data_C.json', **{f'H{i}': f'hsk/data_H{i}.json' for i in (1, 2, 3, 4)}}
D = {s: [w for w in json.load(open(os.path.join(ROOT, f), encoding='utf-8'))['LIB'] if w.get('c') != 'ex'] for s, f in F.items()}
def ck(c, m):
    print('ok ' if c else 'BAD', m)
    if not c: bad.append(m)
ST = """()=>{const m=document.getElementById('main'),t=x=>{const e=m.querySelector(x);return e?e.innerText.trim():null};
return{h2:t('h2'),ask:t('.ask'),big:t('.big'),en:t('.ln-en'),k:t('.ln-k'),sc:t('.score'),n:t('.ln-top span'),say:(m.querySelector('.ln-say [data-say]')||{dataset:{}}).dataset.say,go:!!m.querySelector('.ln-go'),nx:!!document.getElementById('nx'),pin:!!document.getElementById('pin'),
list:[...m.querySelectorAll('.ln-list .zh')].map(x=>x.textContent),o:[...m.querySelectorAll('[data-lo].opt')].map(x=>x.textContent),dis:[...m.querySelectorAll('[data-lo].opt')].some(x=>x.disabled)}}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def app(s, prog, dev='iPhone SE'):
            js = f"localStorage.setItem('w15-subj','{s}');if(!localStorage.getItem('write15-v1'))localStorage.setItem('write15-v1',{json.dumps(json.dumps(prog))});"
            g = await page(b, p.devices[dev] if dev else None, js, '2026-12-28T10:00:00+08:00'); g.on('pageerror', lambda e: bad.append('page error ' + str(e))); return g
        async def shot(g, n):
            if OUT: await g.screenshot(path=f'{OUT}/{n}.png')
            o = await g.evaluate("document.documentElement.scrollWidth-innerWidth")
            if o > 0: ck(False, f'{n}: {o}px too wide')
        async def nav(g, v): await g.evaluate("v=>document.querySelector(`nav [data-v=${v}]`).click()", v); await g.clock.run_for(300)
        def right(s, st): 
            by = {w['h']: w for w in D[s]}; w = by[st['say'] if 'Listen' in st['ask'] else st['big']]
            return w['h'], (w['h'] if 'Listen' in st['ask'] else w['e'] if 'mean' in st['ask'] else w['p']), [x.split(' · ')[0] if 'mean' in st['ask'] else x for x in st['o']]
        async def run(g, s, first_wrong=False):
            """finish the open Learn session or lesson check; returns (words shown before their first question, words asked, all choices, last screen)"""
            shown, asked, opt, early = set(), set(), set(), []
            for _ in range(3000):
                st = await g.evaluate(ST)
                if st['sc'] or (not st['ask'] and ('learned' in (st['h2'] or '') or 'You know all' in (st['h2'] or ''))): return shown, asked, opt, st, early
                if 'already know' in (st['h2'] or ''): shown |= set(st['list'])
                if (st['k'] or '').startswith('New word'): shown.add(st['big'])
                if st['nx']: await g.evaluate("document.getElementById('nx').click()"); continue
                if not st['ask']: await g.click('.ln-go'); continue
                if st['dis']: await g.clock.run_for(1400); continue
                if st['pin']:
                    asked.add(st['big']); await g.fill('#pin', {w['h']: w['p'] for w in D[s]}[st['big']]); await g.press('#pin', 'Enter'); continue
                h, r, e = right(s, st); asked.add(h); early += [] if h in shown else [h]
                by = {}; [by.setdefault(w[k], set()).add(w['h']) for w in D[s] for k in ('e', 'h')]; opt |= {frozenset(by[x]) for x in e if x in by}
                i = e.index(r) if not first_wrong else (e.index(r) + 1) % 4; first_wrong = False
                await g.evaluate("i=>document.querySelector(`[data-lo='${i}']`).click()", i); await g.clock.run_for(400)
            return shown, asked, opt, st, early
        les = lambda s, l: {w['h'] for w in D[s] if str(w['l']) == str(l) and w.get('c') != 'pic'}
        # 1. new student: no quiz, no check before Learn
        g = await app('C', {}); await nav(g, 'quiz'); t = await g.inner_text('main'); ck('Go to Learn' in t and not await g.query_selector('#go') and 'learn 12 words first' in t, 'new student: the quiz page sends to Learn'); await shot(g, 'quiz-new')
        await g.click('[data-lc="6"]'); st = await g.evaluate(ST); ck('Learn the 12 words first' in st['h2'] and set(st['list']) == les('C', 6), f"check opened first: \"{st['h2']}\""); await shot(g, 'first')
        await g.click('#lcl'); sh, ask, op, st, early = await run(g, 'C'); ck(sh == ask == les('C', 6) and not early, f'Learn shows all {len(sh)} words before it asks them'); far = [x for x in op if not x & les('C', 6)]; ck(not far, f'answer choices only from the lesson {far}')
        await g.click('[data-ln="lc:6"]'); await g.clock.run_for(200); _, a2, op, st, _ = await run(g, 'C', True); ck(a2 == sh, f"the check asks the same {len(a2)} words, {st['sc']}"); ck(all(x & sh for x in op), 'choices in the check: learned words only')
        await g.click('#again'); await g.clock.run_for(200); st = await g.evaluate(ST); ck(bool(st['ask']), 'the check can be repeated after a mistake')
        await nav(g, 'quiz'); ck('12 mixed questions from the 12 words' in await g.inner_text('main'), 'quick quiz: only the learned words'); await shot(g, 'quiz-12'); await g.click('#go'); q = set()
        for _ in range(12):
            q |= set(await g.evaluate("[...document.querySelectorAll('.opt.zh,.q .big')].map(x=>x.textContent)")); await g.click('.opt'); await g.click('#qn')
        ck(q <= sh, f'quick quiz words and choices are learned words {q - sh}')
        # 2. words from other subjects and words that were only written: shown in Learn, not skipped
        L6 = sorted(les('C', 6)); pr = {h: {'r': 0, 'm': 0, 'x': 0, 'q': 7, 'v': 1, 'va': 1} for h in L6[:3]} | {h: {'r': 10, 'm': 0, 'x': 0} for h in L6[3:5]}
        g = await app('C', pr); await nav(g, 'quiz'); await g.click('[data-lc="6"]'); st = await g.evaluate(ST); ck('Learn 9 words first' in st['h2'], f"3 learned + 2 written: \"{st['h2']}\""); await g.click('#lcl'); st = await g.evaluate(ST)
        ck(set(st['list']) == set(L6[:5]) and 'You already know 5 of the 12' in st['h2'], f"\"{st['h2']}\""); await shot(g, 'known'); await g.click('.re [data-ln^="re:"]'); st = await g.evaluate(ST); ck('already know 4' in st['h2'], 'Learn again moves a word to the new words')
        sh, ask, _, st, early = await run(g, 'C'); ck(sh == les('C', 6) and len(ask) == 8 and not early, f'all 12 words shown, {len(ask)} asked'); await g.click('[data-ln="lc:6"]'); await g.clock.run_for(200); _, a2, _, st, _ = await run(g, 'C'); ck(a2 <= sh and st['sc'] == '12/12', f"check {st['sc']}")
        # 3. all words written in an older version: one look at the list, then the check
        g = await app('C', {h: {'r': 10, 'm': 0, 'x': 0} for h in L6}); await nav(g, 'quiz'); await g.click('[data-lc="6"]'); await g.click('#lcl'); st = await g.evaluate(ST); ck('You know all 12' in st['h2'] and len(st['list']) == 12, 'all known: the list is shown'); await shot(g, 'all-known')
        await g.click('[data-ln="lc:6"]'); await g.clock.run_for(200); ck(bool((await g.evaluate(ST))['ask']), 'then the check opens')
        # 4. old bug: a word wrong in the quiz had q=7 but was not memorized and got no questions in Learn
        g = await app('C', {h: {'r': 0, 'm': 0, 'x': 0, 'q': 7, 'vm': 1} for h in L6}); await nav(g, 'learn'); await g.click('.lgrid [data-ln="l:6"]'); sh, ask, _, st, _ = await run(g, 'C'); ck(ask == les('C', 6), f'old progress: {len(ask)} words asked again')
        # 5. every lesson of every subject: the check has no word that Learn does not have
        for s in F:
            ls = sorted({w['l'] for w in D[s]}, key=int); g = await app(s, {}, None) if s[0] != 'H' else None
            if not g: ck(all(les(s, l) for l in ls), f'{s}: {len(ls)} units with words'); continue
            await nav(g, 'learn'); n = 0
            for l in ls:
                await nav(g, 'quiz'); await g.evaluate("l=>{const b=document.querySelector(`[data-lc='${l}']`);b&&b.click()}", l); st = await g.evaluate(ST)
                if set(st['list']) != les(s, l): ck(False, f'{s} {l}: {set(st["list"]) ^ les(s, l)}')
                n += 1; await g.click('#lcl'); st = await g.evaluate(ST)
                if (st['k'] or '')[:8] != 'New word': ck(False, f'{s} {l}: Learn did not open')
            ck(True, f'{s}: {n} lessons, Learn comes first with the same words')
        await b.close()
asyncio.run(main()); print('\n'.join(bad) or 'ALL OK'); sys.exit(1 if bad else 0)
