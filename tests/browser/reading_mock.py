"""Plays the whole Reading mock and each part (Parts 1 and 4 are guessed at random, so low scores there are normal)."""
import asyncio,sys,json,random
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import re
from helper import *
MC=json.load(open(ROOT+'/src/data/data_R.json'))['BANK']['MC']
async def answer(pg,right=True):
    t=await pg.evaluate("""()=>{const m=document.querySelector('.r2');const s=m.querySelector('.rsent,.big3');return {p:+m.querySelector('.tag2').innerText.match(/\\d/)[0],s:s?s.innerText:'',svg:(m.querySelector('.bigpic')||{}).innerHTML||'',tk:[...m.querySelectorAll('#obank .chipw')].map(x=>x.firstChild.textContent),o:[...m.querySelectorAll('.opt>span')].map(x=>x.innerText),tx:(m.querySelector('.rtext')||{}).innerText||''}}""")
    p=t['p']
    if p==2:
        q=next(q for q in MC if q['p']==2 and ''.join(q['s'])==t['s']);await pg.fill('#pyin',''.join(q['sy']) if right else 'xx');await pg.click('#chk')
    elif p==3:
        q=next(q for q in MC if q['p']==3 and sorted(q['tk'])==sorted(t['tk']));seq=q['tk'] if right else q['tk'][::-1]
        for w in seq: await pg.locator('#obank .chipw:not([disabled])',has_text=re.compile('^'+re.escape(w)+'(?![\u4e00-\u9fff])')).first.click()
        await pg.click('#chk')
    elif p==5:
        r={q['h']:q['r'] for q in MC if q['p']==5};i=next((i for i,o in enumerate(t['o']) if r.get(t['s'])==o or r.get(o)==t['s']));await pg.click(f'.opt[data-o="{i if right else (i+1)%6}"]')
    elif p==6:
        q=next(q for q in MC if q['p']==6 and q['h']==t['s']);i=t['o'].index(q['r']);await pg.click(f'.opt[data-o="{i if right else (i+1)%6}"]')
    elif p==7:
        q=next(q for q in MC if q['p']==7 and q['h']==t['s'] and q['tx']==t['tx']);i=t['o'].index(q['o'][0]);await pg.click(f'.opt[data-o="{i if right else (i+1)%3}"]')
    else: await pg.click('.opt[data-o="0"]')
    return p
import re
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        pg=await page(b,p.devices['Pixel 7'])
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(BASE);await pg.wait_for_timeout(2500);await pg.click('#subj [data-s="R"]');await pg.wait_for_timeout(1500)
        print('bar',(await pg.inner_text('#subj')).replace('\n',' '));print('HERO',await pg.inner_text('.hero h2'),(await pg.inner_text('.hero p:not(.eyebrow)'))[:200])
        for d in await pg.eval_on_selector_all('.day','e=>e.map(x=>x.innerText.replace(/Open/g,"").replace(/\\n+/g," | ").slice(0,420))'): print('  ',d)
        mock=lambda:pg.evaluate("document.querySelector('nav [data-v=mock]').click()")
        await mock();await pg.wait_for_timeout(500);print(await pg.eval_on_selector_all('.pcard','e=>e.map(x=>x.innerText.replace(/\\n+/g," | "))'))
        for part in range(1,8):
            await mock();await pg.wait_for_timeout(300)
            if await pg.locator('#quit').count(): await pg.click('#quit')
            await pg.click(f'[data-rp="{part}"]');await pg.wait_for_timeout(300);pass
            right=part not in(2,3);await answer(pg,right);await pg.wait_for_timeout(200)
            print(part,(await pg.inner_text('#fb')).replace('\n',' | ')[:230])
            if part in(2,3,7): pass
            await pg.click('#nx');await pg.wait_for_timeout(150);await answer(pg,not right or part==7);await pg.wait_for_timeout(150);print('   next:',(await pg.inner_text('#fb')).split('\n')[0])
            await pg.click('#quit')
        await pg.click('[data-rf]');seen=[]
        for i in range(35): seen.append(await answer(pg,True));await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(500);print('full order',seen);print((await pg.inner_text('#main'))[:420].replace('\n',' | '))
        await pg.screenshot(path=__import__('tempfile').gettempdir()+'/reading_mock.png',full_page=True)
        print('saved',await pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('write15-v1'))).filter(k=>/mock/.test(k)).join()"),await pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('w15-time')||'{}')).filter(k=>/mock/.test(k)).join()"))
        await pg.evaluate("document.querySelector('nav [data-v=cal]').click()");await pg.wait_for_timeout(500);print('CAL grids',await pg.locator('.cal').count(),[r.replace('\n',' ')[:60] for r in await pg.eval_on_selector_all('.cal-row','e=>e.map(x=>x.innerText)')][-2:])
        print('overflow',await pg.evaluate("document.documentElement.scrollWidth-innerWidth"));print(errs);await b.close()
if __name__=="__main__": asyncio.run(m())
