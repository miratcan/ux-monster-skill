#!/usr/bin/env python3
"""ux-monster finish gate: step 16 validation that the agent cannot skip.

In design or fix mode the agent arms the gate for the page it builds. When the
agent tries to finish, a Stop hook runs the gate: it renders the page with
walk.py and blocks the finish while measurable failures remain. Review mode
never arms it, so the hook stays idle there.

Commands (run from the project folder):
  gate.py arm URL      arm the gate for this page (state in .ux-monster/)
  gate.py check        run the checks now and print PASS or the failures
  gate.py done "WHY"   disarm, e.g. when the user says to ship as it is
  gate.py --hook       Stop-hook entry: reads the hook JSON on stdin

Blocking checks (each one a measurement, not a judgment):
  contrast   text below WCAG AA (4.5:1, large text 3:1), disabled controls excepted
  edge       a form control whose only boundary is below 3:1 (WCAG 1.4.11)
  target     a control under 24x24 CSS px on mobile, links inside running text excepted
  hscroll    horizontal scroll at 390px

Failures that share a cause are reported as one line: every text with the same
color on the same ground, every control edge with the same color on the same
surround. That is usually one token to change.

A failure that is wrong for this page is waived in .ux-monster/waivers.json:
  [{"check": "target", "match": "Only my shifts", "reason": "..."}]
"match" is a substring of one element's failure line (element, text, colors).
Waivers apply per element, before grouping. The reason goes into the report.

If no file in the project changed since the last blocked round, the gate does
not render again; it reuses that result and says so. Waivers are re-read every
round, so adding a waiver alone is enough.

The gate blocks at most three rounds, then lets the agent finish and asks it to
report what is still open. If the checks cannot run (no Playwright, page not
reachable), it blocks once to tell the agent why, disarms, and the agent
reports the check as not done.
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

MAX_ROUNDS = 3
HERE = Path(__file__).resolve().parent
SKIP_DIRS = {".git", ".ux-monster", "node_modules", "__pycache__", ".venv", "venv"}
MAX_FILES = 5000
SHOW_PER_GROUP = 4


def state_dir(base):
    return Path(base) / ".ux-monster"


def load(path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False))


def fingerprint(base):
    """Hash of every project file's path, size and mtime; None if too big to scan."""
    h = hashlib.sha1()
    count = 0
    for root, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            path = os.path.join(root, name)
            try:
                st = os.stat(path)
            except OSError:
                continue
            h.update(f"{os.path.relpath(path, base)}|{st.st_size}|{st.st_mtime_ns}\n".encode())
            count += 1
            if count > MAX_FILES:
                return None
    return h.hexdigest()


def run_walk(url, out):
    """Run walk.py; return (report, None) or (None, reason)."""
    cmd = [sys.executable, str(HERE / "walk.py"), url, str(out), "--tabs", "0"]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=240)
    except subprocess.TimeoutExpired:
        return None, "walk.py timed out after 240 s"
    if proc.returncode != 0:
        tail = (proc.stderr or proc.stdout).strip().splitlines()[-1:] or ["no output"]
        return None, f"walk.py failed: {tail[0][:200]}"
    report = load(Path(out) / "report.json", None)
    return (report, None) if report else (None, "walk.py wrote no report")


def failures(report):
    """Flatten a walk report into one item per failing element.

    Each item: check, group (shared cause), item (one element), viewports.
    """
    found = {}

    def add(check, group, item, vp):
        key = (check, group, item)
        found.setdefault(key, []).append(vp)

    for vp in ("desktop", "mobile"):
        data = report.get(vp, {})
        for c in data.get("contrast_below_aa", []):
            if c.get("disabled"):
                continue
            group = f"text {c.get('fg', '?')} on {c.get('bg', '?')}, {c['ratio']}:1, needs {c['need']}:1"
            add("contrast", group, f"{c['el']} \"{c['text']}\"", vp)
        for c in data.get("control_edges_below_3", []):
            group = f"control edge {c.get('edge', '?')} on {c.get('around', '?')}, {c['ratio']}:1, needs 3:1"
            add("edge", group, f"{c['el']} \"{c['name']}\"", vp)
    mobile = report.get("mobile", {})
    for t in mobile.get("targets_under_24px", []):
        if not t.get("inlineInText"):
            add("target", f"{t['w']}x{t['h']}px ({t['measured']}), needs 24x24",
                f"{t['el']} \"{t['name']}\"", "mobile")
    if mobile.get("horizontal_scroll"):
        add("hscroll", "the page scrolls sideways at 390px", "page", "mobile")
    return [{"check": c, "group": g, "item": i, "vps": vps} for (c, g, i), vps in found.items()]


def apply_waivers(items, waivers):
    open_, waived = [], []
    for it in items:
        line = f"{it['item']} {it['group']}"
        w = next((w for w in waivers if w.get("check") == it["check"] and w.get("match", "\0") in line), None)
        if w:
            waived.append({**it, "reason": w.get("reason", "")})
        else:
            open_.append(it)
    return open_, waived


def grouped_lines(items, prefix="FAIL"):
    groups = {}
    for it in items:
        groups.setdefault((it["check"], it["group"]), []).append(it)
    lines = []
    for (check, group), members in groups.items():
        vps = sorted({vp for m in members for vp in m["vps"]})
        names = [m["item"] for m in members]
        shown = ", ".join(names[:SHOW_PER_GROUP])
        more = f" (+{len(names) - SHOW_PER_GROUP} more)" if len(names) > SHOW_PER_GROUP else ""
        count = f"{len(names)} elements: " if len(names) > 1 else ""
        reason = f" [waived: {members[0]['reason']}]" if prefix == "waived" else ""
        lines.append(f"  {prefix} {check}: {group} ({'+'.join(vps)}). {count}{shown}{more}{reason}")
    return lines


def measure(base, state):
    """Render and measure; returns (items, error). Saves the raw items in state."""
    sd = state_dir(base)
    report, err = run_walk(state["url"], sd / "last-walk")
    if err:
        return None, err
    return failures(report), None


def check(base):
    sd = state_dir(base)
    state = load(sd / "gate.json", None)
    if not state or not state.get("armed"):
        return "idle", [], []
    items, err = measure(base, state)
    if err:
        state["last"] = {"result": "error", "reason": err, "at": time.time()}
        save(sd / "gate.json", state)
        return "error", [err], []
    open_, waived = apply_waivers(items, load(sd / "waivers.json", []))
    return ("fail" if open_ else "pass"), open_, waived


def hook():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        event = {}
    base = event.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    sd = state_dir(base)
    state = load(sd / "gate.json", None)
    if not state or not state.get("armed"):
        return 0  # not armed: review mode or no build in this folder

    fp = fingerprint(base)
    last = state.get("last", {})
    unchanged = bool(fp) and last.get("result") == "fail" and fp == state.get("fingerprint") and "items" in last
    if unchanged:
        items = last["items"]
    else:
        items, err = measure(base, state)
        if err:
            # Never trap the agent on a broken environment: block once so the
            # agent learns why (stderr reaches it only on a block), then disarm.
            state.update(armed=False, last={"result": "error", "reason": err, "at": time.time()})
            save(sd / "gate.json", state)
            print(f"ux-monster gate could not run: {err}. The gate is now off. "
                  "Finish, and report step 16 as a check that could not be done, with this reason.", file=sys.stderr)
            return 2

    open_, waived = apply_waivers(items, load(sd / "waivers.json", []))
    if not open_:
        state.update(armed=False, last={"result": "pass", "waived": grouped_lines(waived, "waived"), "at": time.time()})
        save(sd / "gate.json", state)
        return 0

    rounds = state.get("rounds", 0) + 1
    state.update(rounds=rounds, fingerprint=fp,
                 last={"result": "fail", "items": items, "open": grouped_lines(open_), "at": time.time()})
    save(sd / "gate.json", state)

    lines = [f"ux-monster gate: FAIL, round {rounds} of {MAX_ROUNDS}. Page: {state['url']}"]
    if unchanged:
        lines.append("No project file changed since the last round, so the page was not rendered again: "
                     "same measurements, waivers re-applied. Fix the cause, waive with a reason, or, if the "
                     "user asked to ship as it is, run gate.py done.")
    lines += grouped_lines(open_)
    lines += grouped_lines(waived, "waived")
    if rounds >= MAX_ROUNDS:
        state["armed"] = False
        save(sd / "gate.json", state)
        lines.append("Round limit reached. Finish now and list every open FAIL above in your report as not fixed.")
        print("\n".join(lines), file=sys.stderr)
        return 0
    if not unchanged:
        lines += [
            "A line with several elements usually has one cause, such as one color token. Fix the cause.",
            "Fix these, then finish again; the gate re-renders the page.",
            "A FAIL that is wrong for this page: add it to .ux-monster/waivers.json "
            '({"check": ..., "match": <element or text>, "reason": ...}) and give the reason in the report. '
            "Never game the measurement.",
            'If the user told you to ship as it is: run gate.py done "<what they said>".',
        ]
    print("\n".join(lines), file=sys.stderr)
    return 2  # Stop hook: block the stop, stderr goes back to the agent


def main(argv):
    if argv[:1] == ["--hook"]:
        return hook()
    base = os.getcwd()
    sd = state_dir(base)
    if argv[:1] == ["arm"] and len(argv) == 2:
        save(sd / "gate.json", {"armed": True, "url": argv[1], "rounds": 0, "armed_at": time.time()})
        print(f"ux-monster gate armed for {argv[1]}. It runs when you finish (state in .ux-monster/).")
        return 0
    if argv[:1] == ["done"]:
        state = load(sd / "gate.json", {})
        state.update(armed=False, done=" ".join(argv[1:]) or "disarmed", done_at=time.time())
        save(sd / "gate.json", state)
        print("ux-monster gate disarmed. Report the open failures and the reason.")
        return 0
    if argv[:1] == ["check"]:
        result, open_, waived = check(base)
        if result == "idle":
            print("ux-monster gate is not armed here. Run: gate.py arm URL")
            return 0
        if result == "error":
            print(f"GATE: ERROR {open_[0]}")
            return 1
        detail = grouped_lines(open_) + grouped_lines(waived, "waived")
        if detail:
            print("\n".join(detail))
        causes = len({(it["check"], it["group"]) for it in open_})
        print("GATE: PASS" if result == "pass" else f"GATE: FAIL ({len(open_)} open, {causes} {'cause' if causes == 1 else 'causes'})")
        return 0 if result == "pass" else 1
    print(__doc__)
    return 64


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
