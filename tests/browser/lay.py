import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        for dev,n in [(p.devices['iPhone SE'],'se'),(p.devices['Pixel 7'],'px')]:
            pg=await (await b.new_context(**dev)).new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file:///home/claude/new/deploy/index.html');await pg.wait_for_timeout(2500)
            await pg.screenshot(path=f'/tmp/l_{n}_plan.png')
            if n=='px':
                await pg.click('#tabbar [data-tv=lib]');await pg.wait_for_timeout(600);await pg.screenshot(path='/tmp/l_px_lib.png')
                await pg.click('#tabbar [data-tv=write]');await pg.wait_for_timeout(1500);await pg.screenshot(path='/tmp/l_px_write.png')
                await pg.click('#tabbar [data-tv=more]');await pg.wait_for_timeout(400);await pg.screenshot(path='/tmp/l_px_more.png')
                await pg.click('#moresheet [data-ms="voice:m"]');await pg.wait_for_timeout(300)
                print('voice male pressed in header:',await pg.get_attribute('[data-voice=m]','aria-pressed'))
                await pg.click('#moresheet [data-ms=mock]');await pg.wait_for_timeout(800)
                print('mock view:',await pg.get_attribute('#tabbar [data-tv=more]','aria-current'),await pg.evaluate("document.querySelector('nav [data-v=mock]').getAttribute('aria-current')"))
                await pg.click('#tabbar [data-tv=track]');await pg.wait_for_timeout(700);await pg.screenshot(path='/tmp/l_px_track.png')
        d=await (await b.new_context(viewport={'width':1200,'height':800})).new_page();d.on('pageerror',lambda e:errs.append(str(e)))
        await d.goto('file:///home/claude/new/deploy/index.html');await d.wait_for_timeout(2500)
        print('desktop: tabbar visible',await d.evaluate("getComputedStyle(document.getElementById('tabbar')).display"),'| top nav',await d.evaluate("getComputedStyle(document.querySelector('body>nav:not(#tabbar)')).display"))
        await d.screenshot(path='/tmp/l_desk.png')
        print('errors:',errs);await b.close()
asyncio.run(m())
