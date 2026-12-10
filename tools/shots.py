#!/usr/bin/env python3
"""Screenshot the theme against a LOCAL throwaway Jellyfin 10.11.11 (never the real server).
Usage: python3 tools/shots.py <outdir> [names...]   names: login home library (needs JF_LIB=<library id>) details details-fallback loading drawer dialog player
Env: JF_URL (default http://localhost:8096), JF_USER/JF_PASS (the throwaway test account) or JF_TOKEN+JF_SERVER_ID+JF_USER_ID, JF_IDS="id1,id2,id3" (film with backdrop, second film, film without)"""
import asyncio, os, sys, json
from playwright.async_api import async_playwright
BASE = os.environ.get("JF_URL", "http://localhost:8096")
USER, PASS = os.environ.get("JF_USER", "tester"), os.environ.get("JF_PASS", "")
TOKEN = os.environ.get("JF_TOKEN")  # alternative to JF_PASS: an access token for the throwaway server (also needs JF_SERVER_ID, JF_USER_ID)
ID_BD, ID_BD2, ID_NOBD = os.environ["JF_IDS"].split(",")
out = sys.argv[1]; names = sys.argv[2:] or ["login", "home", "details", "details-fallback", "loading", "drawer", "dialog"]
os.makedirs(out, exist_ok=True)
SPIN = """() => { const e=document.createElement('div'); e.setAttribute('dir','ltr'); e.className='docspinner mdl-spinner mdlSpinnerActive'; e.id='__spin';
 e.innerHTML='<div class="mdl-spinner__layer mdl-spinner__layer-1"><div class="mdl-spinner__circle-clipper mdl-spinner__left"><div class="mdl-spinner__circle mdl-spinner__circleLeft"></div></div><div class="mdl-spinner__circle-clipper mdl-spinner__right"><div class="mdl-spinner__circle mdl-spinner__circleRight"></div></div></div>'; document.body.appendChild(e); }"""
async def login(pg):
    if TOKEN:
        creds = json.dumps({"Servers": [{"ManualAddress": BASE, "manualAddressOnly": True, "Id": os.environ["JF_SERVER_ID"], "UserId": os.environ["JF_USER_ID"], "AccessToken": TOKEN, "LastConnectionMode": 2, "DateLastAccessed": 9999999999999, "Name": "local"}]})
        await pg.goto(BASE + "/web/index.html"); await pg.wait_for_timeout(1500); await pg.evaluate("c => localStorage.setItem('jellyfin_credentials', c)", creds)
        await pg.goto(BASE + "/web/index.html"); await pg.wait_for_timeout(3000)
        await pg.wait_for_selector("#indexPage:not(.hide) .card", timeout=20000); await pg.wait_for_timeout(3000)
        return
    await pg.goto(BASE + "/web/index.html#/login.html"); await pg.wait_for_selector("#txtManualName", timeout=20000)
    await pg.fill("#txtManualName", USER); await pg.fill("#txtManualPassword", PASS)
    await pg.click("#loginPage button[type=submit]")
    await pg.wait_for_timeout(3000)
    await pg.goto(BASE + "/web/index.html#/home.html"); await pg.wait_for_selector(".homeSectionsContainer .card, .homePage", timeout=20000); await pg.wait_for_timeout(3000)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
        ctx = await b.new_context(viewport={"width": 1920, "height": 1080}); pg = await ctx.new_page()
        msgs = []; pg.on("console", lambda m: msgs.append(m.text) if m.type == "error" else None)
        if "login" in names:
            await pg.goto(BASE + "/web/index.html#/login.html"); await pg.wait_for_selector("#txtManualName"); await pg.wait_for_timeout(1800)
            await pg.screenshot(path=f"{out}/login.png")
        if "loading" in names:
            await pg.goto(BASE + "/web/index.html#/login.html"); await pg.wait_for_selector("#txtManualName"); await pg.evaluate(SPIN)
            for i, t in enumerate([400, 700, 700, 700, 700, 700]):  # 0.4, 1.1, 1.8, 2.5, 3.2, 3.9 s
                await pg.wait_for_timeout(t); await pg.screenshot(path=f"{out}/loading-{i}.png")
            await pg.evaluate("document.getElementById('__spin').remove()")
        pg = await ctx.new_page()
        await login(pg)
        if "home" in names:
            await pg.screenshot(path=f"{out}/home.png")
        if "library" in names and os.environ.get("JF_LIB"):
            await pg.goto(f"{BASE}/web/index.html#/movies?topParentId={os.environ['JF_LIB']}&collectionType=movies"); await pg.wait_for_timeout(4000); await pg.screenshot(path=f"{out}/library.png")
        if "drawer" in names:
            await pg.click(".mainDrawerButton"); await pg.wait_for_timeout(900); await pg.screenshot(path=f"{out}/drawer.png"); await pg.reload(); await pg.wait_for_timeout(2500)
        if "details" in names:
            await pg.goto(f"{BASE}/web/index.html#/details?id={ID_BD}"); await pg.wait_for_timeout(3500); await pg.screenshot(path=f"{out}/details.png")
        if "details-fallback" in names:
            await pg.goto(f"{BASE}/web/index.html#/details?id={ID_NOBD}"); await pg.wait_for_timeout(3500); await pg.screenshot(path=f"{out}/details-fallback.png")
        if "dialog" in names:
            await pg.goto(f"{BASE}/web/index.html#/details?id={ID_BD2}"); await pg.wait_for_timeout(2500)
            await pg.wait_for_selector(".mainDetailButtons .btnMoreCommands", state="attached", timeout=15000); await pg.evaluate("[...document.querySelectorAll('.btnMoreCommands')].find(e=>e.offsetParent!==null).click()"); await pg.wait_for_timeout(900); await pg.screenshot(path=f"{out}/dialog.png"); await pg.keyboard.press("Escape")
        if "player" in names:
            await pg.goto(f"{BASE}/web/index.html#/details?id={ID_BD}"); await pg.wait_for_timeout(2500)
            await pg.evaluate("(document.querySelector('.mainDetailButtons .btnResume:not(.hide)')||document.querySelector('.mainDetailButtons .btnPlay')).click()"); await pg.wait_for_timeout(2500); await pg.mouse.move(900, 700); await pg.wait_for_timeout(800)
            await pg.screenshot(path=f"{out}/player.png")
        print("console errors:", [m for m in msgs if "favicon" not in m][:5])
        await b.close()
asyncio.run(main())
