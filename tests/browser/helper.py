"""Shared helper for the browser tests: serves this folder at http://app.test/ inside Playwright (no server needed), logged in as "Test".
Setup once:  pip install playwright && playwright install chromium"""
import mimetypes, os
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); BASE = 'http://app.test/'
async def route(r):
    u = r.request.url[len(BASE):].split('?')[0] or 'index.html'
    if u.startswith('api/'): return await r.fulfill(status=200, content_type='application/json', body='{"ok":true,"progress":{}}')
    p = os.path.join(ROOT, u)
    if os.path.isfile(p): return await r.fulfill(status=200, content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream', body=open(p, 'rb').read())
    await r.fulfill(status=404, body='not found')
# logged in, no reminder card, no WeChat card
INIT = ("(()=>{const g=Storage.prototype.getItem;Storage.prototype.getItem=function(k){if(k=='w15-rem'){const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}return g.call(this,k)}})();"
        "localStorage.setItem('w15-tok','x');localStorage.setItem('w15-name','Test');localStorage.setItem('w15-wx',JSON.stringify({j:1}));")
async def page(browser, dev=None, js='', time=None):
    """dev = a Playwright device (p.devices['iPhone SE']) or {'viewport':…}; js = extra JS before the app starts; time = fake date (ISO, +08:00)."""
    c = await browser.new_context(**(dev or {'viewport': {'width': 1280, 'height': 900}}), timezone_id='Asia/Shanghai')
    await c.route(BASE + '**', route); await c.add_init_script(INIT + js); g = await c.new_page()
    if time: await g.clock.install(time=time)
    await g.goto(BASE); await g.wait_for_timeout(1500)
    if time: await g.clock.run_for(3000)
    await g.wait_for_timeout(1000); return g
