<!-- Logo goes here: <p align="center"><img src="docs/logo.png" width="160" alt="ux-monster"></p> -->

<h1 align="center">ux-monster</h1>

<p align="center"><b>A UX lead for your coding agent.</b><br/>
It designs and reviews interfaces, and it only says what it can prove.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-skill-d97757" alt="Claude Code skill">
  <img src="https://img.shields.io/badge/license-MIT-24292f" alt="MIT license">
</p>

AI-built screens look fine until something changes. ux-monster checks what happens then.

**Before:** a dashboard built by an agent, right after the member cancels.

![Before: the top card says "You have no upcoming shifts" while the schedule below still marks Dec 6 as "Your shift"](docs/case-study/shots/readme/before-cancel.png)

The top card says she has no shifts. The schedule below still lists hers. She is a member until January 1.

**After ux-monster:** one banner with the end date, and her next shift where she looks for it.

![After: a banner says the membership ends January 1 and shifts still count; the next shift, Sunday December 6, is shown](docs/case-study/shots/readme/after-cancel.png)

## Quick start

In Claude Code:

```text
/plugin install ux-monster --marketplace miratcan/ux-monster-skill
```

Then ask your agent:

```text
review this screen: http://localhost:3000/settings
design an onboarding flow for a meal-planning app
review and fix the checkout page
```

## What you get

**A review that ranks what breaks the user's job,** with evidence for every line. A real finding from the [case study](docs/case-study/review-before.md), condensed:

```text
High [Interaction]: After cancelling, the dashboard tells three different stories
The member is still active until January 1, but half the page acts as if she is already gone.

Evidence  Top card: "You have no upcoming shifts." Schedule: Dec 6 and Dec 16 still
          marked "Your shift". Booking form enabled, then refuses. Membership card:
          "You keep access until January 1, 2027."
Meaning   She has a shift in four days. If she believes the top card, the greenhouse
          goes unwatered.
Work      Treat a cancellation as effective at the end of the period, everywhere.
          Say it once, at the top.
```

**A finish gate when it builds.** The agent cannot hand over a page that fails what can be measured. Here it catches two problems, then a third that the first fix created:

![The gate finds two failures, a fix creates a third, the gate catches it, then passes](docs/media/gate.gif)

## Why it is different

| | Review by taste | ux-monster |
|---|---|---|
| Where it looks | The happy path | Empty, error and no-permission states first |
| What counts as a finding | An opinion | A claim tied to a step, with DOM, render or interaction evidence |
| Elements on the screen | Kept because the brief asked | Removed unless they serve the user's goal |
| Severity | How bad it looks | What it breaks for the task |
| Palette and type | The category's default | Known defaults named; each needs a reason from the brief |
| "Done" | When the code is written | When the page renders and passes the gate |

## How it works

Seventeen steps, each with a done condition.

```mermaid
flowchart TD
    subgraph CTX["Context"]
        S1["<div style='width:175px;height:72px'><b>Context</b><br/>who, goal, attention,<br/>conditions, medium</div>"]
        S2["<div style='width:175px;height:72px'><b>Conflict</b><br/>request vs. context</div>"]
    end
    subgraph DEC["Decisions"]
        S3["<div style='width:175px;height:72px'><b>Existence</b><br/>earns its place</div>"]
        S4["<div style='width:175px;height:72px'><b>Data states</b><br/>empty, loading,<br/>error</div>"]
        S5["<div style='width:175px;height:72px'><b>Hierarchy</b><br/>cost before<br/>novelty</div>"]
        S6["<div style='width:175px;height:72px'><b>Focus</b><br/>where the<br/>eye goes</div>"]
        S7["<div style='width:175px;height:72px'><b>Location</b><br/>where am I</div>"]
        S8["<div style='width:175px;height:72px'><b>Action</b><br/>one primary,<br/>clear labels</div>"]
        S3 ~~~ S6
        S4 ~~~ S7
        S5 ~~~ S8
    end
    subgraph AES["Aesthetic"]
        S9["<div style='width:175px;height:72px'><b>Identity</b><br/>palette, type, signature,<br/>known defaults named</div>"]
    end
    subgraph BLD["Build"]
        S10["<div style='width:175px;height:72px'><b>Accessibility</b><br/>keyboard, contrast,<br/>names</div>"]
        S11["<div style='width:175px;height:72px'><b>Motion</b><br/>only to show<br/>a change</div>"]
        S12["<div style='width:175px;height:72px'><b>Tokens</b><br/>semantic,<br/>no raw values</div>"]
        S13["<div style='width:175px;height:72px'><b>Implementation</b><br/>native primitives</div>"]
        S10 ~~~ S12
        S11 ~~~ S13
    end
    subgraph VAL["Validate"]
        S14["<div style='width:175px;height:72px'><b>Consistency</b><br/>same meaning,<br/>same look</div>"]
        S15["<div style='width:175px;height:72px'><b>Responsive</b><br/>what moves,<br/>what hides</div>"]
        S16["<div style='width:175px;height:72px'><b>Render</b><br/>look and measure</div>"]
        S17["<div style='width:175px;height:72px'><b>Test</b><br/>5 seconds,<br/>first click</div>"]
        S14 ~~~ S16
        S15 ~~~ S17
    end
    CTX --> DEC --> AES --> BLD --> VAL
    VAL -. "design, fix" .-> G{{"Finish gate"}}
```

Every observation goes through a filter before it reaches the report.

```mermaid
flowchart TD
    O["Observation"] --> K{"Tied to a step,<br/>with evidence?"}
    K -- yes --> F["Finding in<br/>the report"]
    K -- no --> X["Dropped or<br/>Not checked"]
```

| Mode | Say | You get |
|---|---|---|
| Review | "review this screen" | A short report: verdict, findings by severity, what holds, what was not checked, what to fix first |
| Design / fix | "design a settings page" | Code built through the chain, rendered and gated before it is called done |
| Review and fix | "review and fix" | The report, a scope question (default: Critical + High + Medium), the fixes, a re-review |

## Case study

A fresh Claude agent, with no skill loaded, built a member dashboard for a fictional community garden. It was a good page. ux-monster found six problems, four of them in states the happy path never shows, and fixed the High and Medium ones.

| When the data fails to load: before | After |
|---|---|
| ![Error above six cards stuck on Loading](docs/case-study/shots/before/08-load-error.png) | ![Error with a Try again button](docs/case-study/shots/after/08-load-error.png) |

<details>
<summary>Measurements and full reports</summary>

| | Before | After |
|---|---|---|
| Form control edge contrast | 1.42:1 | 4.41:1 |
| First announcement on mobile | 2468px | 1009px |
| Watering schedule height on mobile | 908px | 382px |

- [Review report](docs/case-study/review-before.md) and [re-review](docs/case-study/review-after.md)
- The pages: [`before/`](docs/case-study/before/), [`after/`](docs/case-study/after/)
- The walk that produced every frame: [`tools/walk-case.py`](tools/walk-case.py)

</details>

<details>
<summary>Requirements and other ways to install</summary>

The skill itself is plain Markdown and works without anything else. The render script and the finish gate need Python 3 and Playwright:

```bash
pip install playwright && playwright install chromium
```

Without them the gate reports that it could not run, and the review says which checks were not done. The gate keeps its state in `.ux-monster/` in your project; add it to `.gitignore`.

Without the plugin system, copy the skill folder:

```bash
git clone https://github.com/miratcan/ux-monster-skill.git
cp -r ux-monster-skill/ux-monster ~/.claude/skills/ux-monster
```

You can also download `ux-monster.skill` from the Releases page. Any agent that loads `SKILL.md` skills can use it; the finish gate is a Claude Code Stop hook.

</details>

<details>
<summary>Repository layout</summary>

```text
ux-monster/          the skill (this is what you install)
  SKILL.md           modes, chain, done conditions
  references/        steps 1–17, core principle, writing rules, review
  scripts/walk.py    render-and-measure walk
  scripts/gate.py    finish gate (Stop hook)
docs/case-study/     the Fernbrook pages, frames and reports
tools/               scripts used to produce the case study
```

</details>

## License

MIT © 2026 Mirat Can Bayrak
