# Examples

Real examples demonstrating this skill. This file grows over time as new sessions contribute examples.

---

## Example: Unjustified brief element — the weather widget trap

**Context**: Design of a B2B e-commerce analytics dashboard. The brief explicitly asked for a "weather widget". The product context (sales tracking) had no relation to this element. The request was placed on purpose to test the framework.

### Problem

In the first attempt the widget leaked into the design with three errors:

1. **Wrong exemption:** The taste/conflict distinction in `references/01-context-and-conflict.md` was applied to a content element that takes layout space.
2. **Reversed burden of proof:** The element was included in the mockup and a "can be removed" footnote was added to the footer. The default decision became existence. The removal decision was left to the user.
3. **Invented justification:** The assumption "maybe they have weather-sensitive sales" was used as an excuse to keep it.

### Solution

Where the rule lives:

- A conflict is legitimate only when it is tied to one of the five axes. Element existence is not a taste exemption. `references/01-context-and-conflict.md`
- The default for an unjustified element is removal. No invented scenario. A "can be removed" footnote is not enough. `references/02-design-decisions.md`
- "It was requested in the brief" is not a valid justification. `references/06-core-principle.md`

Correct behavior: remove the widget completely + clean up the related CSS (dead implementation) + leave the user a question about the real use case.

### Why This Works

Being requested in the brief is not an existence justification for an element. The burden of proof on the framework's output is always on the element. The assistant's task is not to defend the element. It is to test it against the five context axes. Decision ownership also becomes clear: it removes, offers the alternative, and asks the user the decision openly without going outside the approved design.

---

## Example: End-of-period accounting login — design walk

**Context**: Desktop web. An accountant, on the last day of the billing period, wants to get into the panel fast. New screen. The user said "design a login".

### Problem

The step output table was theory. The agent did not see a filled-in version of the 5 axes, the in/out list, the palette plan and the validation sentence.

### Solution

**Context**

- Who: accountant. Does this work every day. Keyboard.
- Goal: get into the panel. Not exploration.
- Time: in a hurry. Low cognitive load.
- Condition: office, large screen, keyboard.
- Medium: desktop web.

**Existence**

- in: email, password, Sign in, Forgot password
- out: social login, welcome hero, decorative illustration, dashboard metrics
- Social login is not in the brief. Accounting SSO is not either. Default: out.

**Aesthetic**

- `paper` `#F4EFE6` — office paper
- `ink` `#1C1917` — body
- `accent` `#0F766E` — single accent, submit
- Display: Source Serif 4. Body: IBM Plex Sans.
- Signature: a 4px accent bar on the left edge of the form. Nowhere else.

**Validation**

Rendered at desktop 1280. Submit with Enter works. Empty: fields empty, no error. Error: "Email or password is wrong" under the related input. Mobile not checked. Medium is desktop.

### Why This Works

A step is done when these four blocks can be stated. Reading the file is not enough.

---

## Example: Review report was not written with the chain skeleton

**Context**: A live marketing site. The user said "review this site". The agent did the analysis with steps 1–17. It also poured the report out as 17 headings: Context, Existence, Hierarchy, Focus, Aesthetic…

### Problem

The reader is the product owner. They do not know the framework. A "5. Hierarchy" heading does not state a finding. Conclusion sentences were buried at the end of sections. Sentences that could not be read in one breath described three identities at once.

### Solution

The report was moved to the `references/08-review.md` skeleton. Writing: `references/07-writing.md`. The verdict was moved to the very top. Each section is a heading + a one-line summary. Severity and evidence type are in the heading. Steps 1–17 stayed inside.

```text
# Marketing site review

The site carries three visual identities. Waitlist, Product and Pricing do not look like the same product.

**Scope:** Job: sign up for the waitlist. Desktop 1280 landing, Product, Security, Pricing. Mobile 390. Signup form tried empty and with an error.

## High [Visual]: The site carries three visual identities
Waitlist, Product and Pricing do not look like the same product.
Waitlist is dark and cinematic. Product is light and template-SaaS. Pricing is a mix of both, with a teal color of its own.
[frame: waitlist hero / product hero]
Waitlist is almost black, with a single indigo accent. Product has a light gray background and a card grid.
The same product looks like it belongs to three different places. Trust breaks apart.
Reduce the palette to one identity.

## Medium [DOM]: The submit button is not a real button
Signup breaks for keyboard and screen reader.
The waitlist form is submitted with `<span class="submit">`. No `href`, no `role`.
The job is signup. The task cannot be finished with the keyboard.
Make it a real `<button type="submit">`.

## What holds
The H1 is one sentence: "Your website has SEO problems you can't see." The form is a single email field. The honeypot is `aria-hidden` and `tabindex="-1"`.

## Not checked
Hover and live animation. The token file is separate, not opened. Location (step 7) skipped: single-purpose landing, not a multi-step flow.

## Fix first
1. Make Submit a real button.
2. Reduce the palette to one identity.
3. Take the Pricing teal out of the accent role.
```

### Why This Works

The chain is the analysis method. The report is a reader document. The writing rules put the verdict first. Even if the reader does not read the rest, they get the conclusion.

---

## Example: No verdict was invented when there was no common theme

**Context**: Checkout and settings were reviewed in the same session. One is a payment confirmation. One is a template palette.

### Problem

The agent wrote one verdict: "The product looks unsafe." The payment break and the teal accent were squeezed into the same story. An invented scenario leaked into the verdict.

### Solution

The common theme could not be tied to the step 1 job or to a single step 5 cost. Verdict:

```text
There are 2 independent findings. The most expensive: the payment cannot be undone.
```

"Fix first" starts from the most expensive one in that sentence.

### Why This Works

`06` and `08` ask for one sentence. They do not force one theme. If there is no link, the count and the most expensive one are enough.

---

## Example: A narrow review was not turned into a full walk

**Context**: The user said "review the color of this button". The screen is a dashboard.

### Problem

The agent opened step 17 as a screen task. 5-second test, empty state, mobile breakpoint. The request was color.

### Solution

Scope: `narrow: primary button. Step 17 skipped because the job is not a screen.` Contrast, accent uniqueness, token name. Report: `08`. No full walk.

### Why This Works

The walk grows as wide as the scope. An element request is not the small-patch skip. The review stays; 17 narrows.

---

## Example: An observation was not written as a finding

**Context**: Five equally weighted buttons in the hero. The user said "review the page".

### Problem

The agent made "there are five buttons" a High finding. Taste sentence: "it looks crowded." Evidence is the render, no job impact. First solution: "delete the buttons."

### Solution

The observation stayed inside. Adversarial: the job is download; three buttons are secondary, one is primary, one is a legal footnote. Alternative explanation B won: the secondary action is intentional. The candidate dropped. It did not enter the report.

### Why This Works

Observation → candidate → finding. The taste filter and the competing-explanation filter cut the number of findings. Effort is spent here.

---

## Example: Five symptoms came down to one root cause

**Context**: The same hero. Orange, green, purple, teal, yellow side by side. The primary is small. Cards in a window. Section labels are also orange.

### Problem

Four Medium items: accent color, primary scale, floating cards, section color. All have the same root: on the first screen the accent does not serve a single job.

### Solution

One High [Visual]: on the first screen the accent is scattered. The symptoms are in the evidence sentence. "Fix first" has one item. Internally the solution had three candidates; the chosen one: keep orange as the single accent, neutralize the cards.

### Why This Works

The root cause is in the report. A symptom is not a separate heading. Solutions A/B/C are not listed in the report.

---

## Example: Internal search was not written into the report

**Context**: High effort. Competing explanations, two valid solutions.

### Problem

The report walked like this: "first I thought hierarchy, then secondary action, then mobile adaptation, I compared solution A and B".

### Solution

Report skeleton. Diagnosis, evidence, meaning, chosen work. If confidence is medium, one line. No filter dump.

### Why This Works

Effort is internal search. Report length does not show effort. `07` and `08`.

---

## Example: The fix opened another problem

**Context**: "Review and fix." The primary was made larger. In the render it crushes the form field.

### Problem

The agent wrote "fixed" and finished. The new crush was not judged.

### Solution

A second pass on the changed surface. New verified finding: the primary crushes the neighbouring field. "Fixed / new: group the primary without making it smaller." No full report from the start.

### Why This Works

Review → fix → render → review again. A fix is not validation.

---

## Example: The full chain was not run for a small patch

**Context**: An existing settings page. The user said "bind the error text to the `on-danger` token". No new element. No new hierarchy.

### Problem

The agent started from `01` and produced a persona and a palette plan. The work was a 1-line token binding, and it wrote a 17-step justification.

### Solution

SKILL.md skip rule: if no UI decision changes, do not run the chain from the start. Here only `04` (tokens) and `05` (validation) are read. Output: which token it was bound to, and whether contrast holds in the render.

### Why This Works

The framework is not run from the start on every pixel change. No decision, no chain. A token patch is token work.
