import asyncio,json
from playwright.async_api import async_playwright
LAST="(()=>{const m=[...document.querySelectorAll('#ai-msgs .ai-m.a')];return m[m.length-1].innerText})()"
async def ask(pg,q):
    await pg.fill('#ai-q',q);await pg.press('#ai-q','Enter');await pg.wait_for_timeout(1500)
    return await pg.evaluate(LAST)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        # A) no AI reachable (file://) -> answers from the guide
        pg=await (await b.new_context(**p.devices['Pixel 7'])).new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/new/deploy/index.html');await pg.wait_for_timeout(2500)
        await pg.click('#aibtn');await pg.wait_for_timeout(400);await pg.screenshot(path='/tmp/ai1.png')
        await pg.click('[data-aiq="How do I type pinyin correctly?"]');await pg.wait_for_timeout(800)
        print('A1 guide answer:',(await pg.evaluate(LAST))[:220].replace('\n',' / '))
        print('A2:',(await ask(pg,'where can I see the exam dates'))[:200].replace('\n',' / '))
        print('A3 nothing found:',(await ask(pg,'xyzzy plugh'))[:160].replace('\n',' / '))
        await pg.screenshot(path='/tmp/ai2.png')
        await pg.click('.ai-x');print('A closed:',await pg.evaluate("document.getElementById('aipanel').hidden"))
        await pg.click('#tabbar [data-tv=more]');await pg.click('[data-ms=ai]');await pg.wait_for_timeout(300);print('A open from More:',not await pg.evaluate("document.getElementById('aipanel').hidden"))
        # B) website, logged in, AI on (stand-in), daily limit 3
        U='http://127.0.0.1:8080/'
        w=await (await b.new_context(**p.devices['Pixel 7'])).new_page();w.on('pageerror',lambda e:errs.append(str(e)))
        await w.goto(U);await w.wait_for_timeout(2000)
        await w.fill('input[name=name]','Test Student');await w.fill('input[name=wechat]','ai_test_01');await w.check('input[name=consent]')
        await w.click('.gate button[type=submit]');await w.wait_for_timeout(2500)
        await w.click('#aibtn');await w.wait_for_timeout(300)
        print('B1 AI answer:',(await ask(w,'How do I type pinyin? <b>hi</b>'))[:200].replace('\n',' / '))
        r=json.load(open('/tmp/ai_req.json'));sysp=r['body']['system']
        print('B  model:',r['body']['model'],'| guide in prompt:','LESSON CHECK' in sysp,'| context:',sysp.split('Right now')[1][:120])
        print('B  name/wechat sent to AI:',('Test Student' in json.dumps(r)) or ('ai_test_01' in json.dumps(r)))
        print('B  bold rendered, html escaped:',await w.evaluate("(()=>{const m=[...document.querySelectorAll('#ai-msgs .ai-m')];return [m[m.length-1].querySelectorAll('b,li').length, m[m.length-2].innerHTML.includes('&lt;b&gt;')]})()"))
        await w.wait_for_timeout(500);print('B2:',(await ask(w,'and the notebook?'))[:80].replace('\n',' / '))
        print('B  history sent:',len(json.load(open('/tmp/ai_req.json'))['body']['messages']),'turns')
        await w.wait_for_timeout(500);print('B3:',(await ask(w,'third'))[:60]);await w.wait_for_timeout(500)
        print('B4 over limit:',(await ask(w,'how do I hide pinyin'))[:240].replace('\n',' / '))
        await w.screenshot(path='/tmp/ai3.png')
        # C) desktop look
        d=await (await b.new_context(viewport={'width':1280,'height':800})).new_page();d.on('pageerror',lambda e:errs.append(str(e)))
        await d.goto('file:///home/claude/new/deploy/index.html');await d.wait_for_timeout(2000);await d.click('#aibtn');await d.wait_for_timeout(300)
        await d.click('[data-aiq="How does the lesson check work?"]');await d.wait_for_timeout(600);await d.screenshot(path='/tmp/ai4.png')
        print('errors',errs);await b.close()
asyncio.run(m())
