# Troubleshooting

Error → solution mappings for quick reference. This file grows over time as new error cases are discovered.

---

## Error: An unjustified brief element entered the design

**Symptom**: The widget/card requested in the brief stays in the mockup. The footer has a "can be removed" note. Or it is defended with "maybe there is an X scenario".

**Cause**: The burden of proof is reversed. The brief was taken as an existence justification. The aesthetic exemption was applied to a layout element.

**Solution**: The default decision is removal. Do not invent a scenario. Remove it, state the alternative, ask before implementation. Rule: `references/02-design-decisions.md` (Existence Justification) and `references/06-core-principle.md`.

---

## Error: The conflict claim cannot be tied to an axis

**Symptom**: The user is stopped with "this is not a good idea", "this is usually not done", "it would be more modern".

**Cause**: A taste difference was taken as a conflict. Over-policing.

**Solution**: Build a concrete link to one of the five axes. If you cannot, respect the user's decision. Rule: `references/01-context-and-conflict.md`.

---

## Error: The palette came from the category

**Symptom**: Dark background + indigo accent. Or cream background + serif heading. The brief has no night use, no brand, no medium.

**Cause**: The aesthetic identity was chosen from the "this is a SaaS" template, not from the brief. The genericness check was skipped.

**Solution**: `references/03-aesthetic-identity.md`. Palette, typography, one signature element. Every color is tied to an axis. If the answer to "Would I produce this palette from the product type alone?" is yes, confirm the choice consciously or change it.

---

## Error: Written as done without validation

**Symptom**: "The hierarchy holds", "contrast is fine", "it works on mobile too" — no render, no screenshot, no viewport.

**Cause**: The decision was taken as validation. An "I checked" sentence is more harmful than a check left empty.

**Solution**: Render it. If you cannot, say so openly. Rule: `references/05-consistency-and-validation.md`. The same honesty in review: `references/08-review.md`.

---

## Error: The review was written as 17 sections

**Symptom**: Report headings are Context, Existence, Hierarchy, Focus… Conclusion sentences at the end of sections. Sentences of 40 words, nested parentheses.

**Cause**: The analysis skeleton was taken as the report skeleton. The writing rules were not read.

**Solution**: Writing: `references/07-writing.md`. Report: `references/08-review.md`. Verdict first. The heading names the finding. A one-line summary under it. One sentence, one breath. Severity in the heading. A chain name is not a heading.

---

## Error: Bare heading, score table, unexplained jargon

**Symptom**: A score table under `## Accessibility`. No summary sentence. It says "Z-scan is weak", "WCAG fail" and moves on. No verdict under the table.

**Cause**: The heading was taken as a category. The table was taken as a verdict. Framework language was taken as reader language.

**Solution**: `references/07-writing.md`. A one-line claim under the heading. Then evidence, meaning, work. Say it without writing the term. If there is a table, add a "what this table shows" sentence under it. Do not write a score sheet.

---

## Error: 17 steps were run for a small patch

**Symptom**: For a "bind the error color to the token" task, a persona, a palette plan and 5-axis output were produced.

**Cause**: The skip rule was ignored. The framework was taken as a process that must be run from the start on every UI touch.

**Solution**: SKILL.md "When it stops". If the decision does not change, read the related file, do not build the chain from the start.

---

## Error: Code was deleted on a Review request

**Symptom**: The user said "review". The agent deleted the unjustified widget and its CSS.

**Cause**: Design mode and Review got mixed. The "remove" default of the existence justification was applied to the code, not to the report.

**Solution**: Review = report. The delete decision is an item. SKILL.md mode rule.

---

## Error: On Fix, only a report was written

**Symptom**: The user said "fix this screen". The agent wrote a review report. No code.

**Cause**: "Fix" was taken as Review.

**Solution**: SKILL.md mode. Fix = code. A report is written only with "review" or "review and fix".

---

## Error: A URL existed, but only the code was checked

**Symptom**: There is a live page. The report is from the DOM and source files. No screenshot. Crowdedness, spaciousness, real hierarchy are claimed.

**Cause**: Step 16 was skipped. A structural observation was taken as a visual result.

**Solution**: Look at the render. A visual claim is not written without a render. If it could not be done, say "no visual axis" next to the verdict; do not bury it only in the scope. Rule: `references/08-review.md`.

---

## Error: The frame of a visual finding did not enter the report

**Symptom**: The `[Visual]` finding is only a description. A screenshot was taken and stays internal. The reader does not see the frame. Or the caption repeats the heading: "Hierarchy is weak."

**Cause**: The frame was taken as a validation tool, not as report evidence.

**Solution**: Put the frame under the `[Visual]` finding. The caption says the concrete thing seen in the frame. It does not repeat the claim. No walk gallery. Rule: `references/08-review.md` frame in the report.

---

## Error: Step 4 was skipped with a happy-path frame

**Symptom**: The full, successful screen was reviewed. No empty, error, or no-permission. Speculation that the form has "missing states".

**Cause**: The walk ended at one frame. No broken path was tried.

**Solution**: In a screen/flow review, try at least one broken path. If the URL does not allow it, write "state not seen". Do not invent from code. Rule: `references/08-review.md` process.

---

## Error: Copy or hierarchy was rated Low without looking at the job

**Symptom**: The primary gets lost or the signup text is unclear. Severity is Low because the bucket is "polish / copy".

**Cause**: The step 5 bucket was chosen without the step 1 lock.

**Solution**: First the job of the screen. If the job is signup, download or trust, the copy/hierarchy that breaks it can be High. Rule: `references/08-review.md` severity.

---

## Error: In review only 08 was read, steps 1–17 were not scanned

**Symptom**: The report skeleton is correct. Verdict, scope, items are there. No analysis: the job is not stated, no walk, no skipped step.

**Cause**: The `08` report contract was taken as the analysis.

**Solution**: Analysis is steps 1–17. `08` is how to write it. SKILL.md Review line. A step that does not fit is skipped, the reason stays in "Not checked".

---

## Error: A single narrative was invented when there was no common theme

**Symptom**: One is a checkout break, one is a template palette. The verdict is a single story like "the product is unsafe".

**Cause**: A one-sentence verdict was taken as a single theme.

**Solution**: If the theme cannot be tied to the step 1 job or to a single step 5 cost: "There are N independent findings. The most expensive: …" Rule: `references/06-core-principle.md`, `references/08-review.md`.

---

## Error: A narrow request was turned into a full walk

**Symptom**: On "review the color of this button", a 5-second test, empty state and mobile breakpoint were produced.

**Cause**: The screen/flow walk was applied to every review.

**Solution**: Walk as wide as the scope. For an element, step 17 is skipped, the reason is in the scope. Rule: `references/08-review.md` process.

---

## Error: An observation was written as a finding

**Symptom**: "There are five buttons", "there are too many colors" as headings. No adversarial check. The first sentence is the solution.

**Cause**: Pass 1 was poured into the report. Observation, candidate and finding got mixed.

**Solution**: Two passes. Do not open a heading before the filters say yes. `references/08-review.md`.

---

## Error: The taste filter was skipped

**Symptom**: "Not modern", "does not look premium", "generic AI". No context.

**Cause**: Dislike was taken as a justification.

**Solution**: If there is no context / user / product justification, drop it. `references/06-core-principle.md`, `references/08-review.md`.

---

## Error: Symptoms became separate findings

**Symptom**: The same root cause as five Medium items. The report got longer, "Fix first" has 11 lines.

**Cause**: No deduplication. The root cause was not asked.

**Solution**: "Is this a symptom of another finding?" Symptom goes to evidence, root goes to the heading. `references/08-review.md`.

---

## Error: Severity was chosen from the observation

**Symptom**: Low contrast → High. The element is a footnote, the task finishes.

**Cause**: The bucket was chosen before the user/product impact.

**Solution**: Finding → impact → severity. Contrast alone is not High. `references/08-review.md` severity.

---

## Error: The first solution was written, no alternative explanation

**Symptom**: "The button is small, make it larger." Secondary action or a system constraint was not checked. No A/B/C.

**Cause**: The first explanation and the first solution won.

**Solution**: State the competing cause. Once the problem is certain, solutions A/B/C, choose, write only the chosen one. `references/08-review.md`.

---

## Error: Internal search entered the report

**Symptom**: "First I thought this", a filter dump, three solutions side by side. The report shows effort through length.

**Cause**: Very high effort was taken as a long report.

**Solution**: Generate, question, compare, eliminate, verify — inside. Report: the `07` skeleton. `references/08-review.md` effort.

---

## Error: A line without evidence stayed in the report

**Symptom**: Three findings. The third has no render, still High [Visual].

**Cause**: No coverage check.

**Solution**: Remove the line without evidence, or move it to "Not checked". If confidence is low and there is no evidence, do not open a heading. `references/08-review.md` evidence matrix.

---

## Error: What holds was invented

**Symptom**: "The hierarchy holds", "the signature is strong" — which element, which evidence: none.

**Cause**: The balance section was taken as a compliment.

**Solution**: A positive line also needs evidence. If there is none, do not write the section. `references/08-review.md`.

---

## Error: Many screens were finished one by one, not compared

**Symptom**: Landing, Pricing, Settings as three separate piles. The same deviation three times. No pattern.

**Cause**: The step 14 comparison pass was skipped.

**Solution**: Put A/B/C side by side. A pattern deviation is a finding. `references/08-review.md` process.

---

## Error: No re-review after the fix

**Symptom**: The primary got larger and crushes the neighbouring field. Closed with "Fixed".

**Cause**: Render validation was taken as judgement.

**Solution**: Fix → render → a second pass on the changed surface. `references/08-review.md` after review.

---

## Error: Diagnosis and solution in the same sentence

**Symptom**: "The hierarchy is weak, so make the primary larger."

**Cause**: The `07` one sentence, one idea rule was skipped.

**Solution**: Diagnosis separate, work separate. The work is the solution chosen internally. `references/07-writing.md`.
