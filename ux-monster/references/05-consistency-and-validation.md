# 14. Consistency

The design must be consistent not only inside one screen, but across the product. Consistency is checked at three levels:

## Visual consistency

Things with the same meaning must look similar — primary actions, secondary actions, destructive actions, headings, metadata, form controls must use the same visual language. Do not spread elements of the same meaning group (e.g. user content, user-defined structure, system metadata) randomly across different contrast levels. Each group must carry a fixed visual weight that matches its level of importance.

## Behavioral consistency

The same interaction must produce the same result — modal close behavior, form validation, loading, error recovery, navigation, keyboard interaction. A component that behaves differently on one screen teaches the user a new rule.

## Semantic consistency

The same concept must be expressed with the same name and structure. Using the words `Delete`, `Remove`, `Discard`, `Destroy` randomly for the same meaning across the product can cause confusion. Keep the terminology of a concept across the system.

## Consistency with the existing system

When creating a new component or pattern, first check whether an equivalent exists in the existing system. Create a new pattern only if the existing pattern is not sufficient, the new usage context is really different, or the existing pattern is meant to be changed on purpose.

---

# 15. Responsive and Adaptive Behavior

Responsive design is not only making the screen smaller. Define how the layout will behave in different viewport/device conditions. Ask: What shrinks? What moves? What is hidden? What is reordered? What stays fixed? Which information keeps its priority? Which interaction changes? On mobile, do not only compress the desktop design.

---

# 16. Validation

The work is not done when a design decision is implemented. Render it and check it. The decision itself is not a validation.

## Visual validation

If possible, review through the real render. `scripts/walk.py` takes desktop and mobile frames and measures text contrast, form control edges, small touch targets, keyboard order and horizontal scroll; `--fail` breaks network requests to show the error path. Its numbers are evidence, not findings. Check: is the hierarchy really visible? Is spacing consistent? Are components grouped correctly? Does the primary action really look primary (if there is one)? Is there unnecessary visual weight? Is the responsive behavior sensible? "The code looks correct" is not enough. The real render matters.

## Finish gate

In design and fix mode, the measurable part of this step is enforced, not trusted. Arm the gate as soon as the page opens in a browser:

```bash
python3 scripts/gate.py arm http://localhost:3000/settings
```

When you finish, a Stop hook renders the page with `scripts/walk.py` and blocks while any of these fail: text contrast below AA, a form control edge below 3:1, a control under 24×24px on mobile (links inside running text excepted), sideways scroll at 390px. Failures that share a cause come as one line: every text in the same color on the same ground is one token to fix, not ten elements. Fix and finish again. If no project file changed, the gate does not render again and says so. It blocks three rounds at most, then asks you to report what is still open.

A failure that is wrong for this page goes into `.ux-monster/waivers.json` with a reason (`{"check": "target", "match": "Only my shifts", "reason": "…"}`), and the reason goes into the report. Never change the page only to satisfy the measurement while the problem stays. If the user says to ship as it is: `python3 scripts/gate.py done "<what they said>"`.

The gate checks what can be measured. Hierarchy, states, copy and the rest of this step are still yours. If the gate could not run, say so: it is a check that was not done.

## Grayscale validation

Remove the colors, mentally or for real. Can the hierarchy still be understood? If all importance is carried through color, gradient or shadow, the hierarchy may be weak. Color must support the hierarchy, not create it alone. This check does not cancel the aesthetic/palette decisions in `references/03-aesthetic-identity.md`. It only tests whether the hierarchy also holds independently of color.

## Accessibility validation

At minimum, check: keyboard navigation, focus visibility, semantic elements, accessible names, form labels, contrast, touch target size, reduced motion, error communication.

## State validation

Check each important data-driven component in the default, empty, loading, error, success states. Depending on the product, also check states such as disabled, offline, partial, permission denied, validation error.

## Responsive validation

At minimum, check the targeted small, normal and large viewport conditions. A desktop design that is only made smaller is not automatically a mobile design.

## If visual review is not possible, do not skip it silently

If the draft cannot be rendered or cannot be reviewed visually (the environment does not offer visual tools, the output is only code), state clearly that this check could not be done, and if needed, ask for a screenshot or confirmation. The same rule applies to every type of validation: writing that a check "was done" does not replace really doing it. **Assuming "I checked it" or writing a sentence that looks like it is worse than not checking at all** — because it shows an unvalidated decision as validated.

---

# 17. User Testing Hypothesis

If the design needs to be validated with real user behavior, produce a testable hypothesis.

**5-second test:** When the user sees the screen for 5 seconds, they must be able to notice the critical status information.

**First-click test:** When the user wants to do a specific task, their first click must be on the expected action.

**Task completion:** The user must be able to complete the task without extra guidance.

These tests turn design decisions from aesthetic preference into measurable hypotheses.
