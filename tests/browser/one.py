import asyncio
from playwright.async_api import async_playwright
JS="""()=>{const b=document.getElementById('bx');const vis=[...b.querySelectorAll('.bx')].filter(x=>getComputedStyle(x).display!='none');
const d=vis[0]&&vis[0].querySelector('div');return {one:b.classList.contains('one'),boxes:b.querySelectorAll('.bx').length,visible:vis.length,size:d&&d.getBoundingClientRect().width,steps:document.getElementById('bxsteps')?document.getElementById('bxsteps').innerText.replace(/\\n/g,' '):null}}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        pg=await (await b.new_context(**p.devices['Pixel 7'])).new_page();pg.on('pageerror',lambda e:errs.append(str(e)+' @ '+(e.stack or '')[:300]))
        await pg.goto('file:///home/claude/new/deploy/index.html');await pg.wait_for_timeout(2500)
        # lesson check
        await pg.click('#tabbar [data-tv=lib]');await pg.wait_for_timeout(500)
        await pg.click('text=Lesson check');await pg.wait_for_timeout(800)
        for i in range(40):
            lab=await pg.inner_text('.lab')
            if '1 character)' not in lab: break
            await pg.click('#idk');await pg.wait_for_timeout(300);await pg.click('#nx');await pg.wait_for_timeout(500)
        print('LC',lab,await pg.evaluate(JS))
        await pg.screenshot(path='/tmp/o_lc.png')
        await pg.click('#bxsteps [data-bxi="1"]');await pg.wait_for_timeout(200)
        print('LC tap 2:',await pg.evaluate("[...document.querySelectorAll('#bx .bx')].map(x=>x.classList.contains('cur'))"))
        # quiz
        await pg.click('#tabbar [data-tv=more]');await pg.wait_for_timeout(300);await pg.click('#moresheet [data-ms=quiz]');await pg.wait_for_timeout(800)
        st=await pg.query_selector('text=/Start|New quiz/')
        found=False
        for i in range(120):
            if await pg.query_selector('#bx'):
                k=await pg.evaluate("document.querySelectorAll('#bx .bx').length")
                if k>1: found=True;break
                await pg.click('#show');await pg.wait_for_timeout(200)
            elif await pg.query_selector('.opt'):
                await pg.click('.opt')
            else:
                btn=await pg.query_selector('#re, button.btn');
                if btn: await btn.click()
                await pg.wait_for_timeout(400);continue
            await pg.wait_for_timeout(150)
            q=await pg.query_selector('#qn')
            if q: await q.click();await pg.wait_for_timeout(300)
        print('quiz found 2+ char write:',found, await pg.evaluate(JS) if found else '')
        if found: await pg.screenshot(path='/tmp/o_qz.png')
        # desktop unchanged
        d=await (await b.new_context(viewport={'width':1200,'height':800})).new_page()
        await d.goto('file:///home/claude/new/deploy/index.html');await d.wait_for_timeout(2000)
        print('errors',errs);await b.close()
asyncio.run(m())
