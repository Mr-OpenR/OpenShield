#!/usr/bin/env python3
# Runs the public AdBlockTest page (https://adblock.turtlecute.org/) in headless Chromium and
# saves a screenshot and the page text. AdBlockTest is made by TurtleCute (Turtlecute33/adblocktest,
# CC BY-NC-SA 4.0); this script only visits the live page and does not copy its code.
import argparse, datetime, os
from playwright.sync_api import sync_playwright

p = argparse.ArgumentParser()
p.add_argument("--url", default="https://adblock.turtlecute.org/")
p.add_argument("--label", required=True)
p.add_argument("--out", required=True)
a = p.parse_args()
os.makedirs(a.out, exist_ok=True)
stamp = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")

with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(a.url, wait_until="load", timeout=120000)
    page.wait_for_timeout(25000)          # give the page's test scripts time to finish
    page.screenshot(path=os.path.join(a.out, "screenshot.png"), full_page=True)
    text = page.inner_text("body")
    browser.close()

with open(os.path.join(a.out, "page.txt"), "w", encoding="utf-8") as f:
    f.write(text)
with open(os.path.join(a.out, "results.md"), "w", encoding="utf-8") as f:
    f.write("## AdBlockTest - %s\n\nTested: %s\nPage: %s\n\n```text\n%s\n```\n"
            % (a.label, stamp, a.url, text[:6000]))
print("saved", a.out)
