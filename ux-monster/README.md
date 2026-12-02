# ux-monster

A framework that carries UI design from context to design decisions, design tokens, platform-native implementation and validation. It judges an existing interface with steps 1–17. Internal judgment is filtered in `08`; the report is written to the same skeleton.

Used for web, mobile, desktop and framework-agnostic UI work.

## Installation

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r ux-monster ~/.claude/skills/ux-monster
```

Grok:

```bash
mkdir -p ~/.grok/skills
cp -r ux-monster ~/.grok/skills/ux-monster
```

Or clone the repo into your skills directory.

## Contents

- `SKILL.md` — Mode, chain, step output (router)
- `references/01-context-and-conflict.md` — Context (5 axes) and conflict handling
- `references/02-design-decisions.md` — Existence justification, data states, hierarchy, focus, location, action
- `references/03-aesthetic-identity.md` — Aesthetic identity
- `references/04-tokens-and-implementation.md` — Accessibility, motion, design tokens, implementation
- `references/05-consistency-and-validation.md` — Consistency, responsive, validation, test hypotheses
- `references/06-core-principle.md` — Core principle and decision chain (always on)
- `references/07-writing.md` — Writing rules (every mode)
- `references/08-review.md` — Internal judgment, report skeleton, the report half of review-and-fix
- `examples.md` — Worked examples
- `troubleshooting.md` — Error and fix mappings
- `scripts/walk.py` — Render and measure a page: desktop/mobile frames, text contrast, control edges, touch targets, keyboard order (needs Playwright)
- `scripts/gate.py` — Finish gate: a Stop hook (declared in `SKILL.md`) that blocks finishing a design/fix while measured failures remain
- `LICENSE.txt` — License terms

The skill uses progressive disclosure: SKILL.md gives the map, and each reference file is read when its step is reached.

## Usage

Review = analysis with steps 1–17, internal judgment and report in `08`. Fix / design = code. Review and fix = report first, then the scope question (default Critical + High + Medium), fix in "Fix first" order, render, re-review. Design files `01` → `05`. Writing `07`. Form `06`.

## License

Complete terms in [LICENSE.txt](LICENSE.txt).
