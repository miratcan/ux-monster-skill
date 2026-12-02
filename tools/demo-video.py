"""Record the seeded-checkout demo video from the real pages.

Usage:
  python3 tools/demo-video.py http://127.0.0.1:4176/ docs/media
  python3 tools/demo-video.py http://127.0.0.1:4176/ out --hd --music song.mp3 --music-start 2

Serve docs/demo first. Plays the before page, spotlights each finding of
docs/demo/review.md on the real element with the report's own heading, then
shows the fixed page. Writes checkout-demo.mp4 and checkout-demo.gif via ffmpeg.
--hd records at 1920x1080 (same layout, 1.5x pixel density) and skips the GIF.
--music adds a soundtrack from --music-start seconds, faded in and out and
normalised to -14 LUFS (YouTube's reference loudness).
Set CHROMIUM_PATH to use an installed Chromium.
"""
import argparse
import base64
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import ViewportSize, sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("url")
ap.add_argument("out")
ap.add_argument("--hd", action="store_true", help="1920x1080, no GIF")
ap.add_argument("--music", help="audio file for the soundtrack")
ap.add_argument("--music-start", type=float, default=0.0, help="seconds into the audio to start from")
args = ap.parse_args()
BASE = args.url.rstrip("/") + "/"
OUT = Path(args.out)
OUT.mkdir(parents=True, exist_ok=True)
SIZE: ViewportSize = {"width": 1280, "height": 720}
SCALE = 1.5 if args.hd else 1
W, H = int(1280 * SCALE), int(720 * SCALE)
NAME = "checkout-demo-1080p" if args.hd else "checkout-demo"
SEV = {"Critical": "#e5484d", "High": "#d97757", "Medium": "#d4a72c", "Fix": "#3fb950"}

OVERLAY_JS = r"""
(function () {
  if (window.__uxm) return;
  const css = `
  #uxm-layer{position:fixed;inset:0;pointer-events:none;z-index:99999;font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}
  #uxm-spot{position:fixed;border:3px solid #fff;border-radius:10px;box-shadow:0 0 0 9999px rgba(10,12,16,.55);transition:all .45s ease;opacity:0}
  #uxm-cap{position:fixed;left:50%;bottom:28px;transform:translateX(-50%) translateY(12px);max-width:1180px;width:calc(100% - 64px);
    background:#0d1117;color:#f0f6fc;border-radius:12px;padding:18px 26px;box-shadow:0 12px 40px rgba(0,0,0,.45);opacity:0;transition:all .4s ease}
  #uxm-cap.on,#uxm-spot.on{opacity:1}#uxm-cap.on{transform:translateX(-50%) translateY(0)}
  #uxm-cap .tag{display:inline-block;font:800 17px/1 inherit;letter-spacing:.04em;text-transform:uppercase;color:#1b1f24;border-radius:6px;padding:7px 10px;margin-right:12px;vertical-align:4px}
  #uxm-cap .title{font-size:30px;font-weight:700;line-height:1.25}
  #uxm-cap .sub{font-size:22px;color:#c9d1d9;margin-top:8px;line-height:1.35}
  #uxm-card{position:fixed;inset:0;background:#0d1117;color:#f0f6fc;display:grid;place-content:center;text-align:center;opacity:0;transition:opacity .5s ease}
  #uxm-card.on{opacity:1}#uxm-card h1{font-size:46px;margin:0 0 14px;letter-spacing:-.02em}#uxm-card p{font-size:21px;color:#9198a1;margin:6px 0}
  #uxm-card code{font:18px ui-monospace,Menlo,monospace;color:#f0f6fc;background:#151b23;border:1px solid #3d444d;border-radius:8px;padding:10px 16px;display:inline-block;margin-top:18px}
  `;
  const style = document.createElement('style'); style.textContent = css; document.head.appendChild(style);
  const layer = document.createElement('div'); layer.id = 'uxm-layer';
  layer.innerHTML = '<div id="uxm-spot"></div><svg id="uxm-arrow" width="100%" height="100%" style="position:fixed;inset:0;opacity:0;transition:opacity .3s ease">'
    + '<defs><marker id="uxm-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
    + '<path d="M0,0 L10,5 L0,10 z" fill="#fff" stroke="#0d1117" stroke-width="1.2" stroke-linejoin="round"/></marker></defs>'
    + '<line id="uxm-halo" stroke="#0d1117" stroke-width="13" stroke-linecap="round" opacity=".55"/>'
    + '<line id="uxm-line" stroke="#fff" stroke-width="7" stroke-linecap="round" marker-end="url(#uxm-head)"/></svg>'
    + '<div id="uxm-cap"></div><div id="uxm-card"></div>';
  document.body.appendChild(layer);
  window.__uxm = {
    spot(sel, pad) {
      const el = document.querySelector(sel); if (!el) return false;
      const r = el.getBoundingClientRect(), s = document.getElementById('uxm-spot');
      Object.assign(s.style, {left: (r.left - pad) + 'px', top: (r.top - pad) + 'px', width: (r.width + 2 * pad) + 'px', height: (r.height + 2 * pad) + 'px'});
      s.classList.add('on'); return true;
    },
    cap(tag, color, title, sub, atTop) {
      const c = document.getElementById('uxm-cap');
      c.style.top = atTop ? '28px' : 'auto'; c.style.bottom = atTop ? 'auto' : '28px';
      c.innerHTML = `<span class="tag" style="background:${color}">${tag}</span><span class="title">${title}</span>` + (sub ? `<div class="sub">${sub}</div>` : '');
      c.classList.add('on');
    },
    arrow() {
      const s = document.getElementById('uxm-spot').getBoundingClientRect();
      const c = document.getElementById('uxm-cap').getBoundingClientRect();
      const svg = document.getElementById('uxm-arrow'), line = document.getElementById('uxm-line');
      const capAbove = c.bottom <= s.top - 24, capBelow = c.top >= s.bottom + 24;
      if (!capAbove && !capBelow) { svg.style.opacity = 0; return; }
      const sx = s.left + s.width / 2;
      const x1 = Math.min(Math.max(sx, c.left + 60), c.right - 60);
      const y1 = capAbove ? c.bottom + 6 : c.top - 6;
      const y2 = capAbove ? s.top - 10 : s.bottom + 10;
      for (const l of [line, document.getElementById('uxm-halo')]) {
        l.setAttribute('x1', x1); l.setAttribute('y1', y1); l.setAttribute('x2', sx); l.setAttribute('y2', y2);
      }
      svg.style.opacity = 1;
    },
    clear() { document.getElementById('uxm-spot').classList.remove('on'); document.getElementById('uxm-cap').classList.remove('on'); document.getElementById('uxm-arrow').style.opacity = 0; },
    card(html) { const k = document.getElementById('uxm-card'); k.innerHTML = html; k.classList.add('on'); },
    uncard() { document.getElementById('uxm-card').classList.remove('on'); },
  };
})();
"""


def ui(page):
    page.evaluate(OVERLAY_JS)


def show(page, selector, tag, title, sub="", hold=3400, pad=8):
    page.locator(selector).first.scroll_into_view_if_needed()
    page.evaluate("(s) => document.querySelector(s).scrollIntoView({block: 'center'})", selector)
    page.wait_for_timeout(450)
    page.evaluate("([s, p]) => window.__uxm.spot(s, p)", [selector, pad])
    # Keep the caption off the element: if the element sits low, the caption goes on top.
    low = page.evaluate("(s) => document.querySelector(s).getBoundingClientRect().bottom > innerHeight - 230", selector)
    page.evaluate("([t, c, ti, su, top]) => window.__uxm.cap(t, c, ti, su, top)", [tag, SEV[tag], title, sub, low])
    page.wait_for_timeout(500)
    page.evaluate("window.__uxm.arrow()")
    page.wait_for_timeout(hold)
    page.evaluate("window.__uxm.clear()")
    page.wait_for_timeout(450)


def card(page, html, hold):
    page.evaluate("(h) => window.__uxm.card(h)", html)
    page.wait_for_timeout(hold)
    page.evaluate("window.__uxm.uncard()")
    page.wait_for_timeout(500)


with sync_playwright() as p:
    exe = os.environ.get("CHROMIUM_PATH")
    browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    tmp = Path(tempfile.mkdtemp())
    ctx = browser.new_context(viewport=SIZE, device_scale_factor=SCALE)
    page = ctx.new_page()

    # Chrome's own screencast: frames arrive with timestamps when the screen changes.
    frames = []
    cdp = ctx.new_cdp_session(page)

    def on_frame(params):
        frames.append((params["metadata"]["timestamp"], params["data"]))
        cdp.send("Page.screencastFrameAck", {"sessionId": params["sessionId"]})

    cdp.on("Page.screencastFrame", on_frame)
    cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 92, "maxWidth": W, "maxHeight": H})

    # Before: the seeded checkout
    page.goto(BASE + "before/")
    ui(page)
    card(page, "<h1>A checkout with planted mistakes</h1>"
               "<p>The kind people and weaker models make.</p><p>ux-monster reviews it.</p>", 3200)
    page.wait_for_timeout(1200)

    show(page, "#cancel-order", "Critical", "The full-width button at the end of the form cancels the order",
         "It sits exactly where the shopper expects to pay.")
    show(page, ".totals", "Critical", "The card is charged $60.50 while the page only ever shows $48.50",
         "Shipping is \"calculated at the next step\". There is no next step.")
    show(page, "#place-order", "High", "\"Place order\" is a small text link above the form",
         "The action that finishes the job looks like navigation.", pad=6)

    page.fill("input[name=email]", "dana@example.com")
    page.click("#place-order")
    page.wait_for_timeout(900)
    show(page, "#errors", "Medium", "Validation errors are a list at the top, not tied to fields",
         "The shopper has to match each message to a field.")

    page.fill("input[name=city]", "Berlin")
    page.fill("input[name=postal]", "10115")
    show(page, ".row:has(input[name=postal])", "Medium", "Fields are named only by placeholders, which disappear on typing",
         "Once a field is filled, nothing says what it is.")
    show(page, "input[name=card]", "Medium", "Field borders are too faint to see the fields",
         "1.99:1 against the card; a control edge needs 3:1. This one was not planted.")

    card(page, "<h1>ux-monster fixes it</h1><p>Scope: Critical, High and Medium.</p>"
               "<p>Then it re-renders, re-reviews, and the finish gate passes.</p>", 2800)

    # After: the fixed checkout
    page.goto(BASE + "after/")
    ui(page)
    page.wait_for_timeout(900)
    show(page, "button[type=submit]", "Fix", "One primary action, at the end of the form, with the total on it",
         "\"Cancel order\" is gone; \"Back to cart\" is the way out.")
    show(page, ".summary", "Fix", "Shipping and the total are shown before payment", "$48.50 + $12.00 = $60.50, on the page and on the button.")
    page.click("button[type=submit]")
    page.wait_for_timeout(900)
    show(page, "form .field:has([aria-invalid=true])", "Fix",
         "Visible labels, and each error under its own field", "Focus moves to the first field that needs attention.")

    card(page, "<h1>ux-monster</h1><p>A UX lead for your coding agent.</p>"
               "<code>/plugin install ux-monster --marketplace miratcan/ux-monster-skill</code>", 3400)

    page.wait_for_timeout(300)
    cdp.send("Page.stopScreencast")
    end = frames[-1][0] + 1.0
    ctx.close()
    browser.close()

# Variable frame rate: each frame lasts until the next one arrived.
lines = []
for i, (ts, data) in enumerate(frames):
    name = tmp / f"f{i:05d}.jpg"
    name.write_bytes(base64.b64decode(data))
    nxt = frames[i + 1][0] if i + 1 < len(frames) else end
    lines.append(f"file '{name}'\nduration {max(nxt - ts, 0.01):.3f}")
lines.append(f"file '{tmp / f'f{len(frames) - 1:05d}.jpg'}'")
(tmp / "list.txt").write_text("\n".join(lines))
mp4 = OUT / f"{NAME}.mp4"
video_only = tmp / "video.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"),
                "-vf", f"fps=30,scale={W}:{H}:flags=lanczos", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-crf", "18" if args.hd else "22", "-preset", "slow", str(video_only)], check=True)
duration = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(video_only)], capture_output=True, text=True, check=True).stdout)
if args.music:
    fade_out = max(duration - 3.5, 0)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video_only), "-ss", str(args.music_start), "-i", args.music,
                    "-filter_complex", f"[1:a]atrim=0:{duration:.3f},afade=t=in:d=1.5,afade=t=out:st={fade_out:.3f}:d=3.5,"
                                       "loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
else:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video_only), "-c", "copy", "-movflags", "+faststart",
                    str(mp4)], check=True)
written = [mp4]
if not args.hd:
    gif = OUT / f"{NAME}.gif"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video_only), "-vf",
                    "fps=10,scale=800:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle",
                    str(gif)], check=True)
    written.append(gif)
print("frames:", len(frames), "duration:", round(duration, 1))
print("written:", [f"{w.name} {w.stat().st_size // 1024}KB" for w in written])
