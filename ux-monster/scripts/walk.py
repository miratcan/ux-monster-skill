#!/usr/bin/env python3
"""Render-and-measure walk for ux-monster reviews (step 16 evidence).

Takes frames at a desktop and a mobile viewport and measures what a reviewer
should not eyeball: text contrast, form control edges, small touch targets,
keyboard order, horizontal scroll, console errors. Optionally breaks network requests to see
the error path (step 4).

Usage:
  python3 walk.py URL OUT_DIR [--fail GLOB ...] [--wait-for SELECTOR] [--tabs N]

Examples:
  python3 walk.py http://localhost:3000/ shots/
  python3 walk.py http://localhost:3000/ shots-api-down/ --fail "**/api/**"

Requires: pip install playwright && playwright install chromium
Set CHROMIUM_PATH to use an already installed Chromium binary instead.

The numbers are evidence for findings, not findings. A contrast failure on a
disabled control or a decorative label may be fine; the reviewer decides
(references/08-review.md, adversarial check).
"""
import argparse
import json
import os
from pathlib import Path

from playwright.sync_api import ViewportSize, sync_playwright

DESKTOP: ViewportSize = {"width": 1280, "height": 900}
MOBILE: ViewportSize = {"width": 390, "height": 844}

# Rough accessible name: label, aria-label, selected option, text, placeholder.
NAME_JS = r"""
const nameOf = (e) => {
  const lab = e.labels && e.labels[0] ? e.labels[0].textContent : '';
  const sel = e.tagName === 'SELECT' && e.selectedOptions[0] ? e.selectedOptions[0].textContent : '';
  const own = ['INPUT', 'SELECT', 'TEXTAREA'].includes(e.tagName) ? '' : e.textContent;
  return (e.getAttribute('aria-label') || lab || sel || own || e.getAttribute('placeholder') || e.name || '')
    .replace(/\s+/g, ' ').trim().slice(0, 40);
};
"""

# Runs in the page. Finds visible text whose contrast is below WCAG AA.
CONTRAST_JS = r"""
() => {
  const parse = (c) => {
    const m = c.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const p = m[1].split(',').map((x) => parseFloat(x));
    return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
  };
  const lin = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const lum = (c) => 0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b);
  const blend = (fg, bg) => ({
    r: fg.r * fg.a + bg.r * (1 - fg.a), g: fg.g * fg.a + bg.g * (1 - fg.a), b: fg.b * fg.a + bg.b * (1 - fg.a), a: 1,
  });
  const backgroundOf = (el) => {
    for (let n = el; n; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return { unknown: true };
      const bg = parse(cs.backgroundColor);
      if (bg && bg.a > 0) return bg.a < 1 ? blend(bg, { r: 255, g: 255, b: 255, a: 1 }) : bg;
    }
    return { r: 255, g: 255, b: 255, a: 1 };
  };
  const hex = (c) => '#' + [c.r, c.g, c.b].map((v) => Math.round(v).toString(16).padStart(2, '0')).join('');
  const label = (el) => {
    const cls = typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/)[0] : '';
    return el.tagName.toLowerCase() + cls;
  };
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    const text = [...el.childNodes].filter((n) => n.nodeType === 3).map((n) => n.textContent.trim()).join(' ').trim();
    if (!text) continue;
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    if (r.width === 0 || r.height === 0 || cs.visibility === 'hidden' || cs.display === 'none') continue;
    const bg = backgroundOf(el);
    if (bg.unknown) continue;
    let fg = parse(cs.color);
    if (!fg) continue;
    const opacity = parseFloat(cs.opacity);
    fg = blend({ ...fg, a: fg.a * (isNaN(opacity) ? 1 : opacity) }, bg);
    const [hi, lo] = [lum(fg), lum(bg)].sort((a, b) => b - a);
    const ratio = Math.round(((hi + 0.05) / (lo + 0.05)) * 100) / 100;
    const size = parseFloat(cs.fontSize);
    const large = size >= 24 || (size >= 18.66 && parseInt(cs.fontWeight, 10) >= 700);
    const need = large ? 3 : 4.5;
    if (ratio < need) out.push({ el: label(el), text: text.slice(0, 40), ratio, need, fg: hex(fg), bg: hex(bg), disabled: el.closest(':disabled') !== null });
  }
  return out.slice(0, 40);
}
"""

# Runs in the page. Form controls whose edge is the only boundary and is below 3:1
# against what surrounds them (WCAG 1.4.11, non-text contrast).
CONTROLS_JS = r"""
() => {
  const parse = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(',').map(parseFloat); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lin = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  const lum = (c) => 0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b);
  const ratio = (a, b) => { const [h, l] = [lum(a), lum(b)].sort((x, y) => y - x); return Math.round(((h + 0.05) / (l + 0.05)) * 100) / 100; };
  const hex = (c) => '#' + [c.r, c.g, c.b].map((v) => Math.round(v).toString(16).padStart(2, '0')).join('');
  const surround = (el) => { for (let n = el.parentElement; n; n = n.parentElement) { const bg = parse(getComputedStyle(n).backgroundColor); if (bg && bg.a > 0) return bg; } return { r: 255, g: 255, b: 255, a: 1 }; };
  """ + NAME_JS + r"""
  const out = [];
  for (const e of document.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=hidden]), select, textarea, button')) {
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height) continue;
    const cs = getComputedStyle(e);
    const around = surround(e);
    const fill = parse(cs.backgroundColor);
    const fillRatio = fill && fill.a > 0 ? ratio(fill, around) : 1;
    if (fillRatio >= 3) continue; // the fill itself marks the control
    const width = parseFloat(cs.borderTopWidth);
    const edge = parse(cs.borderTopColor);
    const edgeRatio = width > 0 && edge && edge.a > 0 ? ratio(edge, around) : 1;
    if (edgeRatio < 3) out.push({ el: e.tagName.toLowerCase(), name: nameOf(e), edge: edge ? hex(edge) : 'none', around: hex(around), ratio: edgeRatio });
  }
  return out.slice(0, 40);
}
"""

# Runs in the page. Interactive elements smaller than 24x24 CSS px (WCAG 2.5.8).
# A control inside a label counts the label's box, since tapping the label works.
TARGETS_JS = r"""
() => {
  """ + NAME_JS + r"""
  return [...document.querySelectorAll('a[href], button, input, select, textarea, summary, [role=button], [tabindex]:not([tabindex="-1"])')]
    .map((e) => ({ e, box: (e.closest('label') || e).getBoundingClientRect() }))
    .filter(({ box: r }) => r.width > 0 && r.height > 0 && (r.width < 24 || r.height < 24))
    .map(({ e, box }) => {
      const inline = e.tagName === 'A' && getComputedStyle(e).display === 'inline' && e.parentElement
        && e.parentElement.textContent.trim().length > e.textContent.trim().length + 20;
      return { el: e.tagName.toLowerCase(), name: nameOf(e), w: Math.round(box.width), h: Math.round(box.height),
               measured: e.closest('label') ? 'label' : 'element', inlineInText: inline };
    })
    .slice(0, 40);
}
"""

FOCUSED_JS = r"""
() => {
  """ + NAME_JS + r"""
  const e = document.activeElement;
  if (!e || e === document.body) return null;
  const name = nameOf(e);
  return e.tagName.toLowerCase() + (name ? ': ' + name : '');
}
"""


def launch(p):
    """CHROMIUM_PATH, else Playwright's own browser, else any Chromium in Playwright's cache.

    The cache fallback covers a common mismatch: the Python package expects one
    browser build while another one is installed.
    """
    exe = os.environ.get("CHROMIUM_PATH")
    if exe:
        return p.chromium.launch(executable_path=exe)
    try:
        return p.chromium.launch()
    except Exception as first_error:
        cache = Path(os.environ.get("PLAYWRIGHT_BROWSERS_PATH") or Path.home() / "Library/Caches/ms-playwright")
        if not cache.exists():
            cache = Path.home() / ".cache/ms-playwright"
        patterns = ["chromium_headless_shell-*/*/chrome-headless-shell",
                    "chromium-*/chrome-mac*/Chromium.app/Contents/MacOS/Chromium",
                    "chromium-*/chrome-linux*/chrome"]
        for pattern in patterns:
            for candidate in sorted(cache.glob(pattern), reverse=True):
                try:
                    return p.chromium.launch(executable_path=str(candidate))
                except Exception:
                    continue
        raise first_error


def walk(page, url, out, prefix, args, report):
    page.goto(url)
    if args.wait_for:
        page.wait_for_selector(args.wait_for)
    page.wait_for_timeout(args.settle)
    page.screenshot(path=out / f"{prefix}.png")
    page.screenshot(path=out / f"{prefix}-full.png", full_page=True)
    report[prefix] = {
        "page_height": page.evaluate("document.documentElement.scrollHeight"),
        "horizontal_scroll": page.evaluate("document.documentElement.scrollWidth > innerWidth"),
        "contrast_below_aa": page.evaluate(CONTRAST_JS),
        "control_edges_below_3": page.evaluate(CONTROLS_JS),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("out")
    ap.add_argument("--fail", action="append", default=[], help="glob of requests to abort, repeatable")
    ap.add_argument("--wait-for", help="CSS selector that marks the page as ready")
    ap.add_argument("--tabs", type=int, default=30, help="how many Tab presses to record (default 30)")
    ap.add_argument("--settle", type=int, default=500, help="ms to wait after load (default 500)")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    report = {"url": args.url, "failed_requests": args.fail}
    console = []

    with sync_playwright() as p:
        browser = launch(p)

        def setup(page):
            page.on("console", lambda m: console.append(m.text) if m.type == "error" else None)
            for pattern in args.fail:
                page.route(pattern, lambda route: route.abort())

        # Desktop: frames, contrast, keyboard order
        ctx = browser.new_context(viewport=DESKTOP)
        page = ctx.new_page()
        setup(page)
        walk(page, args.url, out, "desktop", args, report)
        order = []
        for _ in range(args.tabs):
            page.keyboard.press("Tab")
            focused = page.evaluate(FOCUSED_JS)
            if focused:
                order.append(focused)
        report["desktop"]["tab_order"] = order
        ctx.close()

        # Mobile: frames, contrast, touch targets
        ctx = browser.new_context(viewport=MOBILE, is_mobile=True, has_touch=True, device_scale_factor=2)
        page = ctx.new_page()
        setup(page)
        walk(page, args.url, out, "mobile", args, report)
        report["mobile"]["targets_under_24px"] = page.evaluate(TARGETS_JS)
        ctx.close()

        browser.close()

    report["console_errors"] = console[:20]
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
