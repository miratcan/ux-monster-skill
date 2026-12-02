"""Render the README diagrams (chain and finding filter) as light and dark PNGs.

Usage: python3 tools/diagrams.py docs/media
Set CHROMIUM_PATH to use an installed Chromium. Output: chain-light.png,
chain-dark.png, filter-light.png, filter-dark.png at 2x for crisp display.
"""
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "light": {"bg": "#ffffff", "ink": "#1f2328", "muted": "#59636e", "line": "#d1d9e0",
              "card": "#f6f8fa", "cardline": "#d1d9e0", "accent": "#d97757", "accentink": "#1b1f24"},
    "dark": {"bg": "#0d1117", "ink": "#f0f6fc", "muted": "#9198a1", "line": "#3d444d",
             "card": "#151b23", "cardline": "#3d444d", "accent": "#d97757", "accentink": "#1b1f24"},
}

PHASES = [
    ("Understand", "who, for what, where", [
        ("Context", "who, goal, attention, conditions, medium"),
        ("Conflict", "the request against the context"),
    ]),
    ("Decide", "what earns a place", [
        ("Existence", "earns its place, or goes"),
        ("Data states", "empty, loading, error"),
        ("Hierarchy", "cost before novelty"),
        ("Focus", "where the eye goes"),
        ("Location", "where am I, where next"),
        ("Action", "one primary, clear labels"),
    ]),
    ("Style", "why it looks like itself", [
        ("Identity", "palette, type, one signature; known defaults named"),
    ]),
    ("Build", "how it is made", [
        ("Accessibility", "keyboard, contrast, names"),
        ("Motion", "only to show a change"),
        ("Tokens", "semantic, no raw values"),
        ("Implementation", "native primitives"),
    ]),
    ("Prove", "measured, not assumed", [
        ("Consistency", "same meaning, same look"),
        ("Responsive", "what moves, what hides"),
        ("Render", "look and measure"),
        ("Test", "5 seconds, first click"),
    ]),
]

BASE_CSS = """
* { box-sizing: border-box; margin: 0; }
body { background: var(--bg); color: var(--ink); width: 880px;
       font-family: -apple-system, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif; }
.wrap { padding: 36px 40px 40px; }
"""

CHAIN_CSS = """
.phase { display: grid; grid-template-columns: 26px 170px 1fr; column-gap: 18px; position: relative; padding-bottom: 26px; }
.rail { position: relative; }
.rail::before { content: ""; position: absolute; left: 12px; top: 8px; bottom: -34px; width: 2px; background: var(--line); }
.dot { position: absolute; left: 6px; top: 4px; width: 14px; height: 14px; border-radius: 50%;
       background: var(--bg); border: 2px solid var(--muted); }
.name { font-size: 17px; font-weight: 650; line-height: 1.2; }
.sub { font-size: 13px; color: var(--muted); margin-top: 4px; }
.steps { display: grid; grid-template-columns: repeat(var(--cols), 1fr); gap: 10px; }
.step { background: var(--card); border: 1px solid var(--cardline); border-radius: 8px; padding: 10px 12px; min-height: 66px; }
.step b { display: block; font-size: 14px; font-weight: 600; }
.step span { display: block; font-size: 12.5px; color: var(--muted); margin-top: 3px; line-height: 1.35; }
.gate { display: grid; grid-template-columns: 26px 1fr; column-gap: 18px; align-items: center; }
.gate .dot { position: static; margin-left: 6px; background: var(--accent); border-color: var(--accent); }
.pill { justify-self: start; display: inline-flex; gap: 10px; align-items: baseline; background: var(--accent);
        color: var(--accentink); border-radius: 999px; padding: 8px 16px; font-size: 14px; font-weight: 650; }
.pill span { font-weight: 400; opacity: .92; font-size: 13px; }
"""

FILTER_CSS = """
.row { display: flex; align-items: center; gap: 14px; }
.box { background: var(--card); border: 1px solid var(--cardline); border-radius: 8px; padding: 12px 16px; font-size: 14px; font-weight: 600; }
.q { border-style: dashed; font-weight: 600; text-align: center; }
.q span { display: block; font-weight: 400; color: var(--muted); font-size: 12.5px; margin-top: 2px; }
.arrow { color: var(--muted); font-size: 20px; }
.out { display: grid; gap: 10px; }
.out .box { display: flex; gap: 10px; align-items: center; font-weight: 500; }
.tag { font-size: 11.5px; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; border-radius: 4px; padding: 2px 6px; }
.yes { background: var(--accent); color: var(--accentink); }
.no { border: 1px solid var(--cardline); color: var(--muted); }
"""


def vars_css(t):
    return ":root{" + "".join(f"--{k}:{v};" for k, v in t.items()) + "}"


def chain_html(t):
    rows = []
    for name, sub, steps in PHASES:
        cards = "".join(f'<div class="step"><b>{s}</b><span>{d}</span></div>' for s, d in steps)
        cols = 3 if len(steps) == 6 else 2 if len(steps) in (2, 4) else 1
        rows.append(f'<div class="phase"><div class="rail"><div class="dot"></div></div>'
                    f'<div><div class="name">{name}</div><div class="sub">{sub}</div></div>'
                    f'<div class="steps" style="--cols:{cols}">{cards}</div></div>')
    gate = ('<div class="gate"><div class="dot"></div><div class="pill">Finish gate'
            '<span>design and fix: blocks until the page passes in a real browser</span></div></div>')
    return f"<style>{vars_css(t)}{BASE_CSS}{CHAIN_CSS}</style><div class='wrap'>{''.join(rows)}{gate}</div>"


def filter_html(t):
    return (f"<style>{vars_css(t)}{BASE_CSS}{FILTER_CSS}</style><div class='wrap'><div class='row'>"
            "<div class='box'>Observation</div><div class='arrow'>→</div>"
            "<div class='box q'>Tied to a step?<span>backed by DOM, render or interaction</span></div>"
            "<div class='arrow'>→</div><div class='out'>"
            "<div class='box'><span class='tag yes'>yes</span>Finding in the report</div>"
            "<div class='box'><span class='tag no'>no</span>Dropped as taste, or listed as not checked</div>"
            "</div></div></div>")


with sync_playwright() as p:
    exe = os.environ.get("CHROMIUM_PATH")
    browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    page = browser.new_page(viewport={"width": 880, "height": 2000}, device_scale_factor=2)
    for theme, t in THEMES.items():
        for name, html in (("chain", chain_html(t)), ("filter", filter_html(t))):
            page.set_content(f"<!doctype html><html><body>{html}</body></html>")
            page.wait_for_timeout(200)
            height = page.evaluate("document.querySelector('.wrap').offsetHeight")
            page.screenshot(path=OUT / f"{name}-{theme}.png",
                            clip={"x": 0, "y": 0, "width": 880, "height": height})
    browser.close()
print("written:", sorted(x.name for x in OUT.glob("*-light.png")) + sorted(x.name for x in OUT.glob("*-dark.png")))
