import asyncio
from playwright.async_api import async_playwright
GEO="""()=>{const r=e=>{const x=document.querySelector(e);if(!x)return null;const b=x.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]};
return {box:r('#bx .bx:not([style*="none"]) div'),go:r('.pb-go'),nb:r('#nbfab'),tab:r('#tabbar'),pop:r('.pb-pop'),view:document.querySelector('#tabbar [aria-current=true]')&&document.querySelector('#tabbar [aria-current=true]').innerText}}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        for dev,n in [(p.devices['Pixel 7'],'px'),(p.devices['iPhone SE'],'se')]:
            pg=await (await b.new_context(**dev)).new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file:///home/claude/new/deploy/index.html');await pg.wait_for_timeout(2500)
            await pg.click('#main [data-go] >> nth=0');await pg.wait_for_timeout(1500)
            await pg.evaluate("window.scrollTo(0,document.body.scrollHeight)");await pg.wait_for_timeout(300)
            print(n,'step 1:',await pg.evaluate(GEO))
            await pg.screenshot(path=f'/tmp/pb_{n}_1.png')
            await pg.click('.pb-go');await pg.wait_for_timeout(500)
            print(n,'after tap (under time):',await pg.evaluate(GEO));await pg.screenshot(path=f'/tmp/pb_{n}_2.png')
            await pg.click('.pb-pop [data-pb=keep]');await pg.wait_for_timeout(300);print(n,'keep -> pop gone:',await pg.query_selector('.pb-pop') is None)
            await pg.click('.pb-go');await pg.wait_for_timeout(300);await pg.click('.pb-pop [data-pb=done]');await pg.wait_for_timeout(1500)
            print(n,'next part:',await pg.inner_text('.pb-go small'),'|',(await pg.inner_text('#main'))[:60].replace('\n',' '))
            await pg.screenshot(path=f'/tmp/pb_{n}_3.png')
            await pg.click('#pbar .pbx');await pg.wait_for_timeout(300);print(n,'hidden:',await pg.evaluate("!!document.getElementById('pbar').hidden"))
            # lesson check box vs buttons
            await pg.click('#tabbar [data-tv=lib]');await pg.wait_for_timeout(500);await pg.click('text=Lesson check');await pg.wait_for_timeout(800)
            print(n,'LC box:',await pg.evaluate(GEO))
        d=await (await b.new_context(viewport={'width':1200,'height':800})).new_page();d.on('pageerror',lambda e:errs.append(str(e)))
        await d.goto('file:///home/claude/new/deploy/index.html');await d.wait_for_timeout(2000)
        await d.click('#main [data-go] >> nth=0');await d.wait_for_timeout(1200)
        print('desktop bar class:',await d.evaluate("document.getElementById('pbar').className"),await d.evaluate("!!document.querySelector('#pbar .pb-t')"))
        print('errors',errs);await b.close()
asyncio.run(m())
