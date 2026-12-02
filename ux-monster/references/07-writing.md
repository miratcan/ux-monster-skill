# Writing rules

Every output written to the user follows this file. Design rationale and review reports alike.

The reader should get the result in one pass. They should not have to untangle the connections in the writer's head.

The internal search does not go into the report. "I considered A, then B" is not written. More effort does not mean longer text.

The review report skeleton is not here. It lives in `references/08-review.md`.

## Sentence length

A sentence must be read and understood in one breath, in one go. Split a sentence that goes past roughly 20–25 words or carries two or three subordinate clauses.

No parentheses inside parentheses. Do not chain three ideas with dashes. Do not line up four observations in one sentence with commas. These are the writer's own connections. The reader cannot untangle them in one pass.

A single short explanatory parenthesis is fine. The rule is in the Jargon section.

Bad: "The site carries two (actually three) identities, one being the waitlist's dark stage, the other the light SaaS ground of Product/Security, and the third Pricing's teal energy that mixes the two."

Good: "The site carries three different visual identities. Waitlist is dark and cinematic. Product/Security is light and template-SaaS. Pricing mixes the two, with a teal of its own."

## Heading + one-line summary

Right under every section heading, before any detail, state the section's result in one sentence. A reader who sees the heading and reads nothing else still gets that sentence.

This sentence also comes before a table, list or code block. Jumping from the heading straight into a table is not allowed.

Bad:

```text
## Accessibility
| Check | Status |
| Contrast | Fail |
```

Good:

```text
## The site carries three visual identities
Waitlist, Product and Pricing do not look like the same product.
Waitlist is dark and cinematic. Product is light and template-SaaS. Pricing mixes the two.
```

The very top of the whole text also has a one-sentence verdict. In design rationale it summarizes the decision taken. In a review its rule lives in `references/08-review.md` (Verdict).

## One sentence, one idea

If a sentence carries two claims, split it. Do not glue a problem and its solution into one sentence.

Bad: "Hierarchy is weak, so the primary needs to get bigger, its contrast needs to go up and the other buttons need to become text actions."

Good: "Hierarchy is weak. The primary does not stand out from the other actions. Leave the primary alone as the only one. Make the others text actions."

## The heading names the finding

A heading is a claim, not a section type.

Bad: `Visual identity`, `Hierarchy`, `Accessibility`.
Good: `The site carries three identities`, `The main job gets lost in the right column`, `The Send button has no accessible name`.

## Claim skeleton

Every claim written to the user goes through this order. Each step is its own sentence.

1. **Claim (diagnosis)** — what is wrong, missing, or decided. This is the heading plus the one-line summary. Do not repeat it in the paragraph.
2. **Evidence** — how we know: a measurement, a screen observation, a click, a context axis.
3. **Meaning** — how the user's job is affected.
4. **Work (solution)** — what should be done. Not the first idea; a choice compared internally. Do not list the alternatives in the report.

Do not glue diagnosis and solution into one sentence. Do not leave a claim without evidence. Do not leave evidence without meaning. Do not rewrite the claim in the paragraph and then move on to the evidence. Positive claims need evidence too.

## Evidence is concrete

An adjective alone is not evidence. "Not modern", "complex", "doesn't feel premium" are not written. Write what you see: color, layout, text, spacing, state.

Bad: "The page has a generic AI aesthetic."
Good: "The background is near-black. The only accent is indigo `#6366F1`. Headings are Inter 600. Nothing in it comes from the brief."

## Jargon

Use a framework or design-literature term only when you cannot say it in everyday language. If you do not have to use it, do not write it.

Bad: "Z-pattern scanning (the eye's tendency to move across the page in a Z shape) is weak."
Good: "The eye does not travel from top left to bottom right. The primary is not at the bottom right."

If you must use the term, add a 4–8 word parenthesis the first time. Later uses are free.

A link is a fallback. If a gloss is not enough, link to a general, reliable source. Do not let the link replace the explanation. Do not make the reader read an encyclopedia in the middle of the output.

Take the reader's technical level from the "Who uses it?" axis in `01`. When in doubt, explain. Do not skip it as "common knowledge".

## Tables

Tables are only for truly parallel, comparable rows. Page × state. Before / after. Palette clash.

A score card is not a finding. Do not write rows like `Clarity 7/10`.

Do not expect the reader to interpret the table. Put one or two sentences right under it: what follows from the table.

## Criticism without an axis is not written

If a claim cannot be tied to one of the five context axes or to a step in the chain, it is a difference in taste. It goes into neither the report nor the rationale. The conflict rule lives in `references/01-context-and-conflict.md`. The decision form lives in `references/06-core-principle.md`.

## The reader does not need to know the chain

Do the analysis with steps 1–17. The file name only tells you which text to read. Do not write the text as 17 sections. Do not open a heading like "5. Hierarchy". The reader is talking about the product, not the framework.
