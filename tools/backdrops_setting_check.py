#!/usr/bin/env python3
"""Checks the details page and the home page with Display > Backdrops ON (the default is OFF) against the LOCAL throwaway server.
Writes <out>/details-backdrops-on.png and <out>/home-backdrops-on.png, then turns the setting back OFF."""
import asyncio, os, sys
from playwright.async_api import async_playwright
BASE = os.environ.get("JF_URL", "http://localhost:8096"); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
ID = os.environ["JF_ID"]
async def setting(pg, on):
    await pg.goto(BASE + "/web/index.html#/mypreferencesdisplay.html"); await pg.wait_for_selector("#chkBackdrops", state="attached"); await pg.wait_for_timeout(1500)
    await pg.evaluate(f"(()=>{{const c=document.querySelector('#chkBackdrops'); if(c.checked!=={str(on).lower()}){{c.click();}} }})()")
    await pg.evaluate("document.querySelector('.btnSave, button[type=submit]').click()"); await pg.wait_for_timeout(1500)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1920, "height": 1080}); pg = await ctx.new_page()
        await pg.goto(BASE + "/web/index.html#/login.html"); await pg.wait_for_selector("#txtManualName")
        await pg.fill("#txtManualName", "tester"); await pg.fill("#txtManualPassword", os.environ["JF_PASS"]); await pg.click("#loginPage button[type=submit]"); await pg.wait_for_timeout(3000)
        await setting(pg, True)
        await pg.goto(f"{BASE}/web/index.html#/details?id={ID}"); await pg.wait_for_timeout(3500); await pg.screenshot(path=f"{out}/details-backdrops-on.png")
        await pg.goto(f"{BASE}/web/index.html#/home.html"); await pg.wait_for_timeout(3500); await pg.screenshot(path=f"{out}/home-backdrops-on.png")
        print(await pg.evaluate("[...document.querySelectorAll('.backgroundContainer')].map(e=>e.className)"))
        await setting(pg, False)
        await b.close()
asyncio.run(main())
