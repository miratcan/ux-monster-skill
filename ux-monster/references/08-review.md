# Review

A review judges an existing interface with steps 1–17. Its output is a report. Code does not change unless asked. This file is not step 18.

Writing: `references/07-writing.md`. Form: `references/06-core-principle.md`. Mode: `SKILL.md`. This file is the review report and the report half of review-and-fix. Code is still design mode.

The internal judgment can be long. The report stays short. "I considered A, then B" is not written into the report. More effort does not mean a longer report.

## When to review

When the user wants an existing screen, flow, mockup, element or live URL reviewed. Triggers: "review", "audit", "what's wrong", "why does it look like this".

If there is a live product or a render, look at it. Do not imagine it from the code. If you could not look, the honesty rule in `references/05-consistency-and-validation.md` applies: do not write a check you could not do as done.

## Analysis and report are separate

The analysis is steps 1–17. The file name (`01`–`05`) only tells you which text to read.

The report uses the reader's order: verdict, scope, verified findings, what holds, not checked, fix first.

The step output table (palette plan, in/out list, token names) is an internal check in a review. It does not go into the report. Do not write the text as 17 sections.

If a step does not fit the product or the scope, skip it and say why. "Relevant" is not a shortcut list. The small-patch skip does not cut a review. "Review this screen" walks all 17.

Existence justification still applies in a review. The default for an element without a reason is removal. The decision goes in the report. Do not delete anything until the user asks for code.

## Effort

Do not say "think harder". Effort is internal search: generate, question, compare, eliminate, verify.

- **Low** — deterministic checks: semantic element, label, heading order, contrast measurement, real link/button.
- **Medium** — an ordinary UX decision: primary action, empty state, one screen's hierarchy.
- **High** — ambiguous or competing candidates. The kinds of evidence diverge. The business impact is unclear.
- **Very high** — competing explanations, more than one valid solution, drift across several screens, re-review after a fix.

A narrow element request stays low or medium. A screen or flow is medium. Raise it when you see a conflict. Report length does not show effort.

## Process

The scope follows the requested surface. The walk widens to match.

**Screen or flow.** Step 17 is on by default. The hypothesis stays internal unless a chosen fix can only be confirmed with users; then it is one sentence at the end of that finding's work, e.g. `Test: 4 of 5 members find their next shift in 5 seconds.`

1. State the job from step 1 in one sentence. Do not open a "Context" heading in the report.
2. Walk that job: first click, task completion, a 5-second look if needed. Where you stop is an observation, not yet a finding.
3. From step 4, try at least one broken path: error, empty, no permission. If the URL does not offer one, write "state not seen" in the scope. Do not make it up from the code.
4. Viewport: the medium from step 1 + one narrow breakpoint from step 15. For web, desktop and one mobile. If the medium is desktop-only, mobile is not required; give the reason in the scope.

**A single element or a single feature.** That element's job. Is it visible, is it clickable, does the contrast hold. No screen-level task completion. Write in the scope: `narrow: [element]. Step 17 skipped because the job is not a screen.`

The interaction minimum is the review form of steps 10 and 16: the primary action, the form submission or validation if there is a form, reaching that action with the keyboard. Taking a frame in a headless browser does not finish step 16. If it could not be done, it is a scope item, not a silent skip.

**More than one screen.** Do a separate comparison pass. Do not finish each screen one by one. Then put A / B / C side by side. Look for visual, behavioral and semantic drift. Drift is the review form of step 14. A pattern drift is a finding, not a single-screen drift.

## Two passes

Do not write the report in the first pass.

**Pass 1 — discovery.** Collect observations. Walk, look, measure. Do not produce candidates. Do not write solutions.

**Pass 2 — judgment.** Turn observations into candidates. Run the filters below. Only verified findings go into the report.

## Observation, candidate, finding

The three layers do not mix.

```text
Observation → Candidate finding → Verified finding
```

An observation is what was seen. A candidate is a claim that has not yet passed the filters. A verified finding is the only layer that goes into the report.

```text
Observation: Five buttons have the same visual weight.
Candidate: The primary does not stand out from the other actions.
Finding: (after the filters say yes) The primary does not stand out from the other actions.
```

Do not write an observation directly as a UX problem. "There are five buttons" is not a finding.

## Evidence matrix

The type of claim picks the type of evidence. If there is no such evidence, the candidate drops or becomes "needs verification". Those that need verification do not become finding headings; they go to "Not checked".

| Claim | Evidence | Report label |
|-------|----------|--------------|
| Semantics, structure | DOM / code | `[DOM]` |
| Visual, hierarchy, spacing, color | Render | `[Visual]` |
| Behavior, hover, keyboard, submission | Interaction | `[Interaction]` |
| User, business, goal | Step 1 context | no label; in the sentence |
| Quantity | Measurement | in the evidence sentence |

Fourteen images in the DOM do not prove the screen looks like fourteen images. Do not write a structural observation as a visual claim. A visual outcome claim needs a render.

If there is a live URL, do not leave the render. If the environment offers a headless browser, take a screenshot. `scripts/walk.py` does the render and the measurements in one run. If the reviewing model cannot read images and has access to a vision-capable tool or partner, have the visual axis verified there and merge the report. If visual verification is not possible, aesthetic, spacing and real-hierarchy claims do not go into the report. Say this both next to the verdict and in "Not checked".

Before writing the report, check coverage: does every candidate have evidence. Drop lines without evidence. If one of three findings has no evidence, that line does not exist; the report has two findings.

## Frames in the report

An internal frame is not enough. A `[Visual]` finding enters the report the reader sees with a frame. In chat, show it under the finding. In HTML or PDF, embed it; do not leave it linked to a separate folder.

The same rule applies to an `[Interaction]` finding when the behavior is visible in a frame: an open menu, a native error bubble, a broken submission. A `[DOM]` finding that is purely structural gets no frame.

A frame is tied to a verified finding. A gallery of the walk does not go into the report. A comparison earns two frames: viewport, before/after, A/B. If a third frame repeats the same claim, drop it.

A caption does not repeat the claim. It says the concrete thing visible in the frame. It is tied to one evidence sentence; if it cannot be, the frame drops.

```text
Bad:  Hierarchy is weak.
Good: Forty cards, all the same size. Each has a Free badge.
```

In a terminal or any chat that cannot display images, put the frame's absolute file path under the finding, with the caption. If the reader will pass the report on, also write it as an HTML or Markdown file with the frames embedded.

If the frame cannot be shown, do not write the finding as a `[Visual]` without a frame. Either include the frame or move the claim to "Not checked".

## Adversarial check

Before a candidate enters the report, answer these questions separately. If any answer is no, drop it or move it to "Not checked".

- Is it really a problem, or an observation?
- Does the evidence matrix carry this claim?
- Is it tied to the step 1 context?
- Does it affect the user's job?
- Is it only an aesthetic preference? (go to the taste filter)
- Is another explanation possible? (go to alternative explanation)
- Is it an independent finding, or a symptom of another finding?

Do not write the answers into the report.

## Taste filter

```text
"I don't like this"
        ↓
Is there a context / user / product reason?
        ↓
    no  → drop
    yes → candidate stays
```

"Not modern", "generic", "doesn't feel premium" are not reasons. The axis rule from `references/06-core-principle.md` and `references/07-writing.md` runs here.

## Alternative explanation

Give at least one competing reason for every candidate. If you cannot eliminate it, keep the reason internal.

```text
"Why is this button small?"
A — hierarchy is broken
B — secondary action, on purpose
C — adaptation to a narrow viewport
D — a constraint of the existing system
```

The first explanation has not won by default. Effort is spent here.

## Root cause and de-duplication

Do not pour a pile of observations into the report.

```text
5 observations → 1 root cause → symptoms
```

Ask every candidate: "Is this a symptom of another finding?" A symptom does not get its own heading. The root cause is the finding. A symptom can go into the evidence sentence.

Writing the same problem five times is a report error.

## Severity

Severity does not come from the observation. The order:

```text
Verified finding → user / product impact → severity
```

First step 1: what is the job of this screen or element? Then the step 5 order. The buckets do not change.

- **Critical** — cost: money, data, security, an irreversible action, the task cannot be completed.
- **High** — a decision dependency or the main job breaks.
- **Medium** — consistency, weak hierarchy, template aesthetics, a missing state.
- **Low** — polish, signature element, copy refinement.

Copy, hierarchy, signature and contrast are not automatically Low or High. "Contrast is low" alone is not High. The role of the affected element and its effect on the task pick the bucket. If the job is sign-up, download or trust, a finding that breaks it can be High. Structural accessibility is High or Critical if the task cannot be finished; if it is only semantic order, it is Medium.

Write the severity in the heading: `Critical [DOM]: The payment cannot be undone`.

**Known gaps.** If the user already said a feature is not built yet, its absence is not a finding. Write it in the scope as a known gap. If the gap breaks the job in a way the user may not have seen (a dead end, a promise the screen cannot keep), it is a finding; say in the evidence that the gap is known, and grade the effect, not the absence.

**Fix first** comes from severity. Within the same bucket, what cuts the walk comes before what slows it. Three to five items. The rest stays in the findings and is not promoted to priority. Implementation effort does not set the order.

## Confidence

Severity and confidence are separate. High severity with low confidence is possible.

If confidence is high, do not write it. If it is not high, one sentence in the finding block: `Confidence: low. Needs visual verification.`

Without a render, a hierarchy claim either drops or becomes "Not checked". Do not write "the hierarchy looks weak" as High with high confidence.

## Diagnosis and solution

Diagnosis and work do not stick together in one sentence. This is the claim skeleton from `references/07-writing.md`.

```text
Diagnosis: The primary is visually ambiguous.
Work:      Tone down the competing actions; leave one dominant action.
```

After a verified problem, do not write the first solution that comes to mind.

```text
Problem → solutions A, B, C → compare → choose
```

The comparison stays internal. Only the chosen work goes into the report. Do not skip this step for a large information architecture or hierarchy problem.

Walk the chain effect of the chosen work internally. If navigation changes, do the responsive, component, token and validation scopes change? If they do, carry those steps in review-and-fix. In the review report, do not narrate the chain; the work sentence is still one piece of work.

## Verdict

The report starts with a one-sentence verdict.

If a common theme can be tied to the job from step 1 or to a single step 5 cost, write one story. If it cannot, do not invent a theme. Then the verdict is:

> N independent findings, the most expensive: …

"There are N findings" alone is not a verdict. The most expensive one is required; it comes from the severity lock. "Fix first" starts from the most expensive one in that sentence.

If there is no visual axis, say it next to the verdict: "This report is structural; there is no visual axis."

## Done

Inside: each of steps 1–17 can be stated, or was skipped with a reason. Two passes ran. Every report line is a verified finding. Evidence coverage is complete. What was skipped sits in "Not checked".

Outside: verdict, scope, findings with severity, "what holds" with evidence, not checked, a short priority list. No internal search.

A finding reduces to the review sentence in `references/06-core-principle.md`. If it does not, it is not written into the report.

## Report skeleton

```text
# [Page, flow or element] review

[One-sentence verdict. No common theme: N independent findings, the most expensive: …]
[No visual axis: This report is structural; there is no visual axis.]

**Scope:** What was reviewed. Screen/flow, narrow element, or several screens. Which job. Which viewport. Which data states.

## [Severity] [DOM|Visual|Interaction]: [Finding title]
[Diagnosis — one line.]
[Evidence.]
[Frame — required for [Visual]. Required for [Interaction] when visible in a frame. The caption does not repeat the claim.]
[Meaning — effect on the job.]
[Work — the chosen solution.]
[Confidence only if not high.]

## What holds
[Same evidence requirement, short. If there is nothing, do not invent this section.]

## Not checked
[Checks that could not be done. Skipped steps + reason. Candidates left without evidence. If there is nothing, do not invent this section.]

## Fix first
1. [Most expensive fix]
2. ...
```

The claim order is the claim skeleton in `references/07-writing.md`. Diagnosis = claim. Work = solution. Do not mix them.

A positive line needs evidence too. "The value proposition is strong" is not enough. Which text, where, and why it holds.

## Implementation after a review

If only a review was asked for, leave the report.

If a fix was also asked for in the same message (`review and fix`), finish the report. Then ask for the fix scope:

1. **Critical, High and Medium** — default.
2. **Everything** — Low included.
3. **Critical and High only.**

Critical is in every option. If the user already stated the scope in the request, do not ask. If you cannot ask (non-interactive run), continue with the default and say which scope you used.

The chosen scope moves into design mode in "Fix first" order. Implementation effort does not change the order.

```text
Review → findings → fix → render → re-review
```

Every fix carries its own step reasoning and step 16 validation. A fix may have opened another problem. Run a second pass on the changed surface. If there is a new verified finding, say so. Do not rewrite the full report from the start. "Fixed / still there / new: …" is enough.

A bare "fix" does not open this file.
