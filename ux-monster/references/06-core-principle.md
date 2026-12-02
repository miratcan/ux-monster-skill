# Core Principle

The goal of this skill is not to produce more UI rules. The goal is to tie every design decision and every review finding to this chain:

```text
Context
   ↓
User Need
   ↓
Design Decision
   ↓
Visual / Interaction Hierarchy
   ↓
Data & Accessibility States
   ↓
Aesthetic Identity
   ↓
Design Tokens
   ↓
Platform-Native Implementation
   ↓
Consistency
   ↓
Validation
```

If a decision or review finding cannot be tied to any point in this chain, question it. Criticism that does not fit the form is not written into the report. It is a difference in taste. Writing lives in `references/07-writing.md`. The report skeleton lives in `references/08-review.md`.

These reasons are not enough on their own: "It looks more modern.", "That's how dashboards do it.", "These components usually have it.", "It looks nice.", "Everyone uses it.", "It was like that in Figma.", "The brief asked for it." The assistant also may not defend a decision by inventing hypothetical business scenarios that the user or the product never stated.

Instead, reduce the decision to this form wherever possible:

> User X, under condition Y, is trying to achieve goal Z. So we make decision A. Decision A is implemented with tokens B and platform primitive C. The result is checked with validation method D.

In a review, A is not yet a decision; it is a verified finding. Observations and candidates do not reduce to this form. The implementation sentence is not written until the user asks for a fix. The filters live in `references/08-review.md`. A finding reduces to this form:

> User X, under condition Y, is trying to finish Z. Screen A makes this impossible / harder. Severity B (step 5). Work: C.

The verdict at the top of the report is separate. Its rule lives in `references/08-review.md` (Verdict).

This document deliberately has no separate "completion checklist". Each section (files `01` - `05`) already carries its own checkpoint; repeating them in a separate summary list would make the two sources drift apart when the document is updated. The only way to check whether a decision is complete is to go back to the relevant section itself — not a copy of it.

**Design decision → system decision → implementation decision → validation.**
