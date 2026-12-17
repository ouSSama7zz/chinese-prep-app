import asyncio,json
from playwright.async_api import async_playwright
S=json.load(open('/home/claude/new/site/strokes.json'));LIB=json.load(open('/home/claude/new/site/data.json'))['LIB']
async def drawch(pg,ch,idx):
    sel='#bx .bx.cur div' if await pg.query_selector('#bx.one') else '#bx .bx div'
    el=(await pg.query_selector_all(sel))[0 if '.cur' in sel else idx];await el.scroll_into_view_if_needed();await pg.wait_for_timeout(300);box=await el.bounding_box()
    size=box['width'];pad=round(size*.07);sc=(size-2*pad)/1024
    pt=lambda x,y:(box['x']+2+pad+x*sc, box['y']+2+size-pad-(y+124)*sc)
    for med in S[ch]['medians']:
        x,y=pt(*med[0]);await pg.mouse.move(x,y);await pg.mouse.down()
        for q in med[1:]:
            x,y=pt(*q);await pg.mouse.move(x,y,steps=8)
        await pg.mouse.up();await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(700)
async def openLC(pg):
    await pg.click('#tabbar [data-tv=lib]');await pg.wait_for_timeout(500)
    await pg.click('#chips [data-l="1"]');await pg.wait_for_timeout(500)
    await pg.click('text=Lesson check');await pg.wait_for_timeout(800)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport={'width':412,'height':915})
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/new/deploy/index.html');await pg.wait_for_timeout(2500)
        await openLC(pg)
        en=(await pg.inner_text('.q .en')).strip().lower()
        w=[w for w in LIB if w['l']==1 and w['e'].strip().lower()==en][0];print('word 1:',w['h'],w['p'])
        for i,ch in enumerate(w['h']): await drawch(pg,ch,i)
        await pg.fill('#pin',w['p']);await pg.click('#chk');await pg.wait_for_timeout(600)
        print('result 1:',(await pg.inner_text('.after')).split('\n')[0])
        await pg.click('#nx');await pg.wait_for_timeout(600)
        await pg.click('#idk');await pg.wait_for_timeout(400);await pg.click('#nx');await pg.wait_for_timeout(500)
        st=await pg.evaluate("JSON.parse(localStorage.getItem('w15-lcrun'))");print('saved run: answers',len(st['res']),'of',len(st['list']))
        mem=await pg.evaluate(f"(JSON.parse(localStorage.getItem('write15-v1'))||{{}})['{w['h']}']");print('word 1 memorized now:',bool(mem and mem.get('v')))
        # leave and come back
        await pg.close();pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/new/deploy/index.html');await pg.wait_for_timeout(2500)
        await openLC(pg)
        print('resume panel:',(await pg.inner_text('.lcres p')))
        await pg.screenshot(path='/tmp/lcres.png')
        await pg.click('#lcgo');await pg.wait_for_timeout(600)
        print('continued at:',(await pg.inner_text('.qh')).replace('\n',' | '))
        for i in range(40):
            if not await pg.query_selector('#idk'): break
            await pg.click('#idk');await pg.wait_for_timeout(250);await pg.click('#nx');await pg.wait_for_timeout(400)
        print('end:',(await pg.inner_text('.score')))
        print('run cleared:',await pg.evaluate("localStorage.getItem('w15-lcrun')===null"))
        plan=await pg.evaluate("(JSON.parse(localStorage.getItem('write15-v1'))||{})['#plan2']");print('plan ticks:',plan)
        await pg.click('#tabbar [data-tv=plan]');await pg.wait_for_timeout(800)
        print('plan lc:1 checkbox:',await pg.evaluate("(()=>{const b=[...document.querySelectorAll('#main [data-go=\"lc:1\"]')];const s=b[0]&&b[0].closest('.step');const i=s&&s.querySelector('input[data-pk]');return i?[i.dataset.pk,i.checked]:null})()"))
        print('errors',errs);await b.close()
asyncio.run(m())
