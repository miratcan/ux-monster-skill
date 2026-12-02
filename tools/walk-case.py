"""ux-monster walk for the Fernbrook case study.

Usage: python3 walk-case.py <base-url> <out-dir>
Renders desktop + mobile, tries broken paths (load error, API error, empty data,
post-cancellation state), counts keyboard steps, measures contrast and positions.
The same script runs against before/ and after/ so screenshots are comparable.
"""
import copy
import os
import json
import sys
import urllib.request
from pathlib import Path

from playwright.sync_api import ViewportSize, sync_playwright

BASE = sys.argv[1].rstrip("/") + "/"
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
CHROME = os.environ.get("CHROMIUM_PATH")  # optional: use an already installed Chromium
DESKTOP: ViewportSize = {"width": 1280, "height": 900}
MOBILE: ViewportSize = {"width": 390, "height": 844}
report = {}


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return round((la + 0.05) / (lb + 0.05), 2)


def rgb_to_hex(rgb):
    parts = [int(float(x)) for x in rgb[rgb.index("(") + 1:rgb.index(")")].split(",")[:3]]
    return "#" + "".join(f"{p:02x}" for p in parts)


DATA = json.loads(urllib.request.urlopen(BASE + "data.json").read())


def serve_data(page, data):
    page.route("**/data.json", lambda r: r.fulfill(status=200, content_type="application/json", body=json.dumps(data)))


def api(page, status):
    page.route("**/api/**", lambda r: r.fulfill(status=status, content_type="application/json", body="{}"))


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME) if CHROME else p.chromium.launch()

    # 1) Default, desktop
    ctx = browser.new_context(viewport=DESKTOP)
    page = ctx.new_page()
    page.goto(BASE)
    page.wait_for_selector("[aria-busy=false]")
    page.wait_for_timeout(200)
    page.screenshot(path=OUT / "01-desktop.png")
    page.screenshot(path=OUT / "01-desktop-full.png", full_page=True)

    # Computed border color of form controls vs card surface
    report["control_borders"] = page.evaluate("""() => ['#tool-select', '#booking-date'].map(s => {
        const cs = getComputedStyle(document.querySelector(s));
        return {sel: s, border: cs.borderTopColor, bg: getComputedStyle(document.querySelector(s).closest('.card')).backgroundColor};
    })""")
    for row in report["control_borders"]:
        row["ratio"] = ratio(rgb_to_hex(row["border"]), rgb_to_hex(row["bg"]))

    # Keyboard: Tab presses from page start to the "Book tool" button
    page.keyboard.press("Tab")
    tabs = 1
    while tabs < 60:
        txt = page.evaluate("document.activeElement && document.activeElement.textContent.trim()")
        if txt and txt.startswith("Book tool"):
            break
        page.keyboard.press("Tab")
        tabs += 1
    report["tabs_to_book_tool"] = tabs

    # Tool hint for a single-quantity tool on a date someone may already hold
    page.select_option("#tool-select", "t-tiller")
    report["tiller_hint"] = page.inner_text("#tool-hint")
    page.locator("#tools-title").scroll_into_view_if_needed()
    page.locator("#tools-title").locator("xpath=..").screenshot(path=OUT / "02-booking-hint.png")
    ctx.close()

    # 2) Booking API error
    ctx = browser.new_context(viewport=DESKTOP)
    page = ctx.new_page()
    api(page, 500)
    page.goto(BASE)
    page.wait_for_selector("[aria-busy=false]")
    page.select_option("#tool-select", "t-broadfork")
    page.fill("#booking-date", "2026-12-08")
    page.click("#booking-submit")
    page.wait_for_timeout(400)
    report["booking_error_text"] = page.inner_text("#booking-status")
    ctx.close()

    # 3) Cancellation flow, desktop: dialog, then the page after a successful cancel
    ctx = browser.new_context(viewport=DESKTOP)
    page = ctx.new_page()
    api(page, 200)
    page.goto(BASE)
    page.wait_for_selector("[aria-busy=false]")
    page.click("#open-cancel")
    page.wait_for_selector("dialog[open]")
    page.screenshot(path=OUT / "03-cancel-dialog.png")
    page.check("#cancel-confirm")
    page.click("#cancel-submit")
    page.wait_for_timeout(800)
    page.evaluate("window.scrollTo(0, 0)")
    page.wait_for_timeout(200)
    page.screenshot(path=OUT / "04-after-cancel-top.png")
    page.screenshot(path=OUT / "04-after-cancel-full.png", full_page=True)
    report["after_cancel"] = {
        "next_shift": page.inner_text("#next-shift"),
        "your_shift_badges": page.locator("#schedule .badge").count(),
        "booking_form_enabled": page.is_enabled("#booking-submit"),
    }
    # Try to book after cancelling
    page.select_option("#tool-select", "t-broadfork")
    page.fill("#booking-date", "2026-12-08")
    page.click("#booking-submit")
    page.wait_for_timeout(300)
    report["after_cancel"]["booking_attempt"] = page.inner_text("#booking-status")
    ctx.close()

    # 4) Mobile: first screen, full page, section positions, dialog order
    ctx = browser.new_context(viewport=MOBILE, is_mobile=True, has_touch=True, device_scale_factor=2)
    page = ctx.new_page()
    api(page, 200)
    page.goto(BASE)
    page.wait_for_selector("[aria-busy=false]")
    page.wait_for_timeout(200)
    page.screenshot(path=OUT / "05-mobile.png")
    page.screenshot(path=OUT / "05-mobile-full.png", full_page=True)
    report["mobile_section_top_px"] = page.evaluate("""() => Object.fromEntries(
        [...document.querySelectorAll('main section h2')].map(h => [h.textContent.trim(), Math.round(h.getBoundingClientRect().top + scrollY)]))""")
    report["mobile_page_height"] = page.evaluate("document.documentElement.scrollHeight")
    report["mobile_hscroll"] = page.evaluate("document.documentElement.scrollWidth > innerWidth")
    page.click("#open-cancel")
    page.wait_for_selector("dialog[open]")
    page.screenshot(path=OUT / "06-cancel-dialog-mobile.png")
    report["mobile_dialog_button_order"] = page.evaluate("""() => [...document.querySelectorAll('.dialog__actions .btn')]
        .map(b => ({t: b.textContent.trim(), top: Math.round(b.getBoundingClientRect().top)})).sort((a, b) => a.top - b.top).map(b => b.t)""")
    ctx.close()

    # 5) Empty data
    empty = copy.deepcopy(DATA)
    empty["announcements"] = []
    empty["bookings"] = []
    empty["plot"]["currentPlantings"] = []
    ctx = browser.new_context(viewport=DESKTOP)
    page = ctx.new_page()
    serve_data(page, empty)
    page.goto(BASE)
    page.wait_for_selector("[aria-busy=false]")
    page.locator("#news-title").locator("xpath=..").screenshot(path=OUT / "07-empty-announcements.png")
    report["empty_announcements_text"] = page.inner_text("#announcements")
    ctx.close()

    # 6) Data load failure
    ctx = browser.new_context(viewport=DESKTOP)
    page = ctx.new_page()
    page.route("**/data.json", lambda r: r.abort())
    page.goto(BASE)
    page.wait_for_timeout(600)
    page.screenshot(path=OUT / "08-load-error.png")
    report["load_error_text"] = page.inner_text("main")
    ctx.close()

    browser.close()

(OUT / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
print(json.dumps(report, ensure_ascii=False, indent=2))
