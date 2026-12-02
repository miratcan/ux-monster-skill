# ux-monster

An agent skill that designs and reviews user interfaces the way a strict senior UX lead would. Every element needs a reason to exist. Every finding needs evidence from the real render, the DOM or an interaction.

Works with Claude Code and other agents that load `SKILL.md` skills. MIT licensed.

## Why

Interfaces built by AI agents usually look fine on the happy path. They break when state changes: an empty list, a failed request, a cancelled account. Reviews of those interfaces, by people or by models, tend to be taste: "make it more modern", "this feels cluttered".

ux-monster replaces taste with a chain of seventeen steps, each with a done condition: context (who uses it, for what, with how much attention, under what conditions, on what device), decisions (does each element earn its place, what happens when data is empty or fails, what matters most), aesthetic identity, build, and validation in a real browser.

```mermaid
flowchart LR
    A["<b>Context</b><br/>1–2"] --> B["<b>Decisions</b><br/>3–8"] --> C["<b>Aesthetic</b><br/>9"] --> D["<b>Build</b><br/>10–13"] --> E["<b>Validate</b><br/>14–17"]
    E -. "design, fix" .-> G{{"Finish gate"}}
```

A claim that cannot be tied to the chain does not reach the report.

```mermaid
flowchart LR
    O["Observation"] --> K{"Tied to a step,<br/>with evidence?"}
    K -- yes --> F["Finding in<br/>the report"]
    K -- no --> X["Dropped or<br/>Not checked"]
```

## What it does

| Mode | Trigger | Output |
|---|---|---|
| Review | "review this screen", "audit this page" | A short report: verdict, scope, findings ranked by severity, what holds, what was not checked, what to fix first |
| Design / fix | "design a settings page", "fix this UI" | Code, built through the chain and rendered before it is called done |
| Review and fix | "review and fix" | The report, then a scope question (default: Critical + High + Medium), then fixes, a new render and a re-review of what changed |

## What makes it different

- **Broken paths first.** A screen review must try at least one empty, error or no-permission state. Most of the expensive findings live there.
- **Existence justification.** An element with no tie to the user, the goal, their attention, their conditions or the medium is removed by default. "The brief asked for it" is not a reason.
- **Evidence matrix.** The type of claim picks the type of evidence: structure needs the DOM, visual claims need a render, behavior needs an interaction. Findings carry the label: `[DOM]`, `[Visual]`, `[Interaction]`.
- **Two passes.** Observations first, judgment second. Every candidate goes through an adversarial check, a taste filter and at least one competing explanation before it becomes a finding.
- **Severity from the job, not from the observation.** "Contrast is low" is not automatically High. It depends on what the element does for the task.
- **Frames in the report.** A visual finding without a screenshot is not written.
- **Known defaults, named.** A model cannot see its own defaults, so the skill lists them: violet accents, cream with forest green, one neutral sans for everything, rounded cards with soft shadows. Each needs a reason from the brief, not from the category.
- **A finish gate.** In design and fix mode, a Stop hook renders the page when the agent tries to finish and blocks while contrast, control edges, touch targets or sideways scroll fail. Three rounds at most; false failures are waived with a reason.
- **A render-and-measure script.** [`scripts/walk.py`](ux-monster/scripts/walk.py) takes desktop and mobile frames and measures text contrast, form control edges, touch targets, keyboard order and horizontal scroll. `--fail "**/api/**"` breaks requests to show the error path.

## Case study

A fresh Claude agent, with no skill loaded, built a member dashboard for a fictional community garden from a plain product brief. It is a good page: skip link, 44px targets, a confirmed cancel dialog. ux-monster then reviewed it and fixed the High and Medium findings.

The happy path barely changed. The broken paths did.

| After a successful cancellation | |
|---|---|
| ![Before: the top card says "You have no upcoming shifts" while the member is active until January 1](docs/case-study/shots/before/04-after-cancel-top.png) | ![After: one banner states the end date; the next shift is still shown](docs/case-study/shots/after/04-after-cancel-top.png) |
| **Before:** "You have no upcoming shifts", while the schedule below still marks two shifts as hers and the membership card says access lasts until January 1. | **After:** one banner states the end date. Shifts and bookings keep working until then. |

| When the data fails to load | |
|---|---|
| ![Before: error message above six cards stuck on Loading](docs/case-study/shots/before/08-load-error.png) | ![After: error message with a Try again button, nothing else](docs/case-study/shots/after/08-load-error.png) |
| **Before:** the error, and under it every card stuck on "Loading…" with a working-looking form. | **After:** the error and a way out. |

Measured, before → after: form control edges 1.42:1 → 4.41:1; first announcement on mobile at 2468px → 1009px.

- [Review report (before)](docs/case-study/review-before.md)
- [Re-review (after)](docs/case-study/review-after.md)
- Pages: [`before/`](docs/case-study/before/), [`after/`](docs/case-study/after/). The walk that produced every frame: [`tools/walk-case.py`](tools/walk-case.py)

## Install

Claude Code:

```bash
git clone https://github.com/miratcan/ux-monster-skill.git
mkdir -p ~/.claude/skills
cp -r ux-monster-skill/ux-monster ~/.claude/skills/ux-monster
```

Or download `ux-monster.skill` from the Releases page.

`scripts/walk.py` and the finish gate need Python 3 and Playwright. Without them the skill still works; the gate reports that it could not run. The gate keeps its state in `.ux-monster/` in your project; add it to your `.gitignore`.

```bash
pip install playwright && playwright install chromium
```

## Usage

```text
review this screen: http://localhost:3000/settings
design an onboarding flow for a meal-planning app
review and fix the checkout page
why is this widget here?
```

## Repository layout

```text
ux-monster/          the skill (this is what you install)
  SKILL.md           modes, chain, done conditions
  references/        steps 1–17, core principle, writing rules, review
  scripts/walk.py    render-and-measure walk
docs/case-study/     Fernbrook pages, frames and reports
tools/               scripts used to produce the case study
```

## License

MIT © 2026 Mirat Can Bayrak. See [LICENSE](LICENSE).
