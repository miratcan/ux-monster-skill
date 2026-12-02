"""Make the cropped, annotated before/after frames used at the top of the README.

Usage: python3 tools/readme-frames.py http://127.0.0.1:4173/ docs/case-study/shots/readme
Serve docs/case-study first. Highlights are drawn on real elements (CSS outline),
not on guessed coordinates. Set CHROMIUM_PATH to use an installed Chromium.
"""
import os
import sys
from pathlib import Path

from playwright.sync_api import FloatRect, sync_playwright

BASE = sys.argv[1].rstrip("/") + "/"
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
MARK = "outline: 3px solid #e5484d; outline-offset: 3px; border-radius: 4px;"


def cancelled(page, url):
    page.route("**/api/**", lambda r: r.fulfill(status=200, content_type="application/json", body="{}"))
    page.goto(url)
    page.wait_for_selector("[aria-busy=false]")
    page.click("#open-cancel")
    page.check("#cancel-confirm")
    page.click("#cancel-submit")
    page.wait_for_timeout(800)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(300)


def mark(page, selectors):
    page.evaluate(
        "([sels, css]) => sels.forEach((s) => document.querySelectorAll(s).forEach((e) => e.setAttribute('style', (e.getAttribute('style') || '') + css)))",
        [selectors, MARK],
    )


with sync_playwright() as p:
    exe = os.environ.get("CHROMIUM_PATH")
    browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    clip: FloatRect = {"x": 80, "y": 80, "width": 1120, "height": 520}

    ctx = browser.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=2)
    page = ctx.new_page()
    cancelled(page, BASE + "before/")
    mark(page, ["#next-shift p", "#schedule li.is-mine .badge"])
    page.screenshot(path=OUT / "before-cancel.png", clip=clip)
    ctx.close()

    ctx = browser.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=2)
    page = ctx.new_page()
    cancelled(page, BASE + "after/")
    mark(page, ["#membership-banner", "#next-shift .next-shift__date"])
    page.screenshot(path=OUT / "after-cancel.png", clip=clip)
    ctx.close()

    browser.close()
print("written:", sorted(x.name for x in OUT.iterdir()))
