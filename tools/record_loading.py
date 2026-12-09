#!/usr/bin/env python3
"""Record the loading animation (real theme CSS, local throwaway Jellyfin) to a webm, then ffmpeg makes loading.mp4/.gif.
Usage: python3 tools/record_loading.py <outdir>"""
import asyncio, os, sys, glob, subprocess, shutil
from playwright.async_api import async_playwright
BASE = os.environ.get("JF_URL", "http://localhost:8096"); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
import importlib.util
SPIN = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots.py")).read().split('SPIN = """')[1].split('"""')[0]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1280, "height": 720}, record_video_dir="/tmp/jfrec", record_video_size={"width": 1280, "height": 720})
        pg = await ctx.new_page()
        await pg.goto(BASE + "/web/index.html#/login.html"); await pg.wait_for_selector("#txtManualName")
        await pg.fill("#txtManualName", "tester"); await pg.fill("#txtManualPassword", os.environ["JF_PASS"]); await pg.click("#loginPage button[type=submit]"); await pg.wait_for_timeout(3000)
        await pg.goto(BASE + "/web/index.html#/home.html"); await pg.wait_for_timeout(3500)
        await pg.evaluate(SPIN); await pg.wait_for_timeout(9500)   # a bit over two loops of 4.45 s
        await pg.screenshot(path=os.path.join(out, "loading-frame.png"))
        await ctx.close(); await b.close()
shutil.rmtree("/tmp/jfrec", ignore_errors=True)
asyncio.run(main())
v = glob.glob("/tmp/jfrec/*.webm")[0]
print(v)
