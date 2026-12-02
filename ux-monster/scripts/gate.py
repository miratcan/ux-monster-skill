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

A failure that is wrong for this page is waived in .ux-monster/waivers.json:
  [{"check": "target", "match": "Only my shifts", "reason": "..."}]
"match" is a substring of the failure line. The reason goes into the report.

The gate blocks at most three rounds, then lets the agent finish and asks it to
report what is still open. If the checks cannot run (no Playwright, page not
reachable), it blocks once to tell the agent why, disarms, and the agent
reports the check as not done.
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

MAX_ROUNDS = 3
HERE = Path(__file__).resolve().parent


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


def run_walk(url, out):
    """Run walk.py; return its report dict, or (None, reason)."""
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
    """Turn a walk report into gate failure lines: (check, text)."""
    out = []
    for vp in ("desktop", "mobile"):
        for c in report.get(vp, {}).get("contrast_below_aa", []):
            if not c.get("disabled"):
                out.append(("contrast", f"{vp}: {c['el']} \"{c['text']}\" {c['ratio']}:1, needs {c['need']}:1"))
        for c in report.get(vp, {}).get("control_edges_below_3", []):
            out.append(("edge", f"{vp}: {c['el']} \"{c['name']}\" edge {c['ratio']}:1 against its surround, needs 3:1"))
    mobile = report.get("mobile", {})
    for t in mobile.get("targets_under_24px", []):
        if not t.get("inlineInText"):
            out.append(("target", f"mobile: {t['el']} \"{t['name']}\" {t['w']}x{t['h']}px ({t['measured']}), needs 24x24"))
    if mobile.get("horizontal_scroll"):
        out.append(("hscroll", "mobile: the page scrolls sideways at 390px"))
    # Merge the same failure seen at both viewports into one line.
    merged = {}
    for check, text in out:
        vp, _, rest = text.partition(": ")
        key = (check, rest)
        merged.setdefault(key, []).append(vp)
    return [(check, f"{'+'.join(vps)}: {rest}") for (check, rest), vps in merged.items()]


def apply_waivers(fails, waivers):
    open_, waived = [], []
    for check, text in fails:
        w = next((w for w in waivers if w.get("check") == check and w.get("match", "") in text), None)
        (waived if w else open_).append((check, text, w.get("reason") if w else None))
    return open_, waived


def check(base):
    sd = state_dir(base)
    state = load(sd / "gate.json", None)
    if not state or not state.get("armed"):
        return "idle", [], []
    report, err = run_walk(state["url"], sd / "last-walk")
    if err:
        state["last"] = {"result": "error", "reason": err, "at": time.time()}
        save(sd / "gate.json", state)
        return "error", [err], []
    open_, waived = apply_waivers(failures(report), load(sd / "waivers.json", []))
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

    result, open_, waived = check(base)
    state = load(sd / "gate.json", state)
    if result == "error":
        # Never trap the agent on a broken environment: block once so the
        # agent learns why (stderr reaches it only on a block), then disarm.
        state.update(armed=False)
        save(sd / "gate.json", state)
        print(f"ux-monster gate could not run: {open_[0]}. The gate is now off. "
              "Finish, and report step 16 as a check that could not be done, with this reason.", file=sys.stderr)
        return 2
    if result == "pass":
        state.update(armed=False, last={"result": "pass", "waived": [w[1] for w in waived], "at": time.time()})
        save(sd / "gate.json", state)
        return 0

    rounds = state.get("rounds", 0) + 1
    state["rounds"] = rounds
    state["last"] = {"result": "fail", "open": [f"{c}: {t}" for c, t, _ in open_], "at": time.time()}
    save(sd / "gate.json", state)

    lines = [f"ux-monster gate: FAIL, round {rounds} of {MAX_ROUNDS}. Page: {state['url']}"]
    lines += [f"  FAIL {c}: {t}" for c, t, _ in open_]
    if waived:
        lines += [f"  waived {c}: {t} ({r})" for c, t, r in waived]
    if rounds >= MAX_ROUNDS:
        state["armed"] = False
        save(sd / "gate.json", state)
        lines.append("Round limit reached. Finish now and list every open FAIL above in your report as not fixed.")
        print("\n".join(lines), file=sys.stderr)
        return 0
    lines += [
        "Fix these, then finish again; the gate re-renders the page.",
        "A FAIL that is wrong for this page: add it to .ux-monster/waivers.json "
        '({"check": ..., "match": ..., "reason": ...}) and give the reason in the report. Never game the measurement.',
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
        print(f"ux-monster gate armed for {argv[1]} (state in {sd}). It runs when you finish.")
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
        for c, t, _ in open_:
            print(f"FAIL {c}: {t}")
        for c, t, r in waived:
            print(f"waived {c}: {t} ({r})")
        print("GATE: PASS" if result == "pass" else f"GATE: FAIL ({len(open_)} open)")
        return 0 if result == "pass" else 1
    print(__doc__)
    return 64


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
