import asyncio
from playwright.async_api import async_playwright
G="""()=>{const r=s=>{const x=document.querySelector(s);if(!x||!x.getClientRects().length)return null;const b=x.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]};return {ai:r('#aifab'),hi:r('#aihi'),next:r('.pb-go'),nb:r('#nbfab'),box:r('#bx .bx:not([style*="none"]) div')}}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        pg=await (await b.new_context(**p.devices['Pixel 7'])).new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/new/deploy/index.html');await pg.wait_for_timeout(3200)
        print('plan',await pg.evaluate(G));await pg.screenshot(path='/tmp/b1.png')
        await pg.click('#aihi button');await pg.click('#main [data-go] >> nth=0');await pg.wait_for_timeout(1000)
        print('lib + next',await pg.evaluate(G));await pg.screenshot(path='/tmp/b2.png')
        await pg.click('#tabbar [data-tv=write]');await pg.wait_for_timeout(1200);await pg.click('button:has-text("你们")');await pg.wait_for_timeout(1200)
        el=await pg.query_selector('#bx .bx.cur div');await el.scroll_into_view_if_needed();await pg.evaluate('window.scrollBy(0,180)');await pg.wait_for_timeout(300)
        print('write',await pg.evaluate(G));await pg.screenshot(path='/tmp/b3.png')
        await pg.click('#aifab');await pg.wait_for_timeout(500);await pg.screenshot(path='/tmp/b4.png')
        print('fab hidden when open:',await pg.evaluate("!document.getElementById('aifab').getClientRects().length"))
        dk=await (await b.new_context(**p.devices['Pixel 7'],color_scheme='dark')).new_page();dk.on('pageerror',lambda e:errs.append(str(e)))
        await dk.goto('file:///home/claude/new/deploy/index.html');await dk.wait_for_timeout(1500);await dk.click('#aifab');await dk.wait_for_timeout(300)
        await dk.click('[data-aiq="How do I use the notebook?"]');await dk.wait_for_timeout(600);await dk.screenshot(path='/tmp/b5.png')
        d=await (await b.new_context(viewport={'width':1280,'height':800})).new_page();d.on('pageerror',lambda e:errs.append(str(e)))
        await d.goto('file:///home/claude/new/deploy/index.html');await d.wait_for_timeout(3200);await d.screenshot(path='/tmp/b6.png')
        print('desktop',await d.evaluate(G))
        print('errors',errs);await b.close()
asyncio.run(m())
