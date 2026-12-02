# 1. Clarify the Context

Before making design decisions, understand these five axes. They are not a strict order. They feed each other.

## Who uses it?

Role, need, experience level and purpose of use. "A tool for software houses" is not enough. Will an accountant, a CEO, an engineer or a customer use it?

One screen can serve more than one user type. For example: a manager who does a quick check, an expert who does detailed analysis. In this case, do not try to pick a single persona. For each persona, extract the core goal, attention span, information need and frequency of use separately. These different needs are later solved with layered information in the Hierarchy and Focus sections.

## What are they trying to achieve?

What is the user's real work on the screen? Getting information, making a decision, entering data, completing a transaction, solving a problem, gaining trust, discovering something, consuming content. Even for the same user, the design can change when the goal changes.

## How much time and attention will they give?

Think about the cognitive load the user can give to the experience. Some products aim to keep the user inside. In others, the best experience is for the user to finish the task as fast as possible and leave. For example: social media → discovery and continuity; accounting entry → speed and low cognitive load; emergency interface → fast perception and low error tolerance. The point is not only how long the screen stays open, but how much attention the user can give at that moment.

## Under what physical or situational conditions?

Small screen, large screen, low light, bright environment, noisy environment, busy hands, use while moving, touch use, keyboard-heavy use, distraction. The same user can need a different interface in different conditions.

## What is the medium and target device?

Web, mobile, desktop, native app, cross-platform app, another UI environment. If the platform is not specified, do not assume silently. State clearly which medium was chosen.

The platform alone is not enough. "Desktop web" is a very broad definition: small laptop, large monitor, low/high resolution, touch+mouse, keyboard-first use can affect the design. If needed, define the target viewport or device class.

## Research the existing context first

Extract as much information as possible from the existing product, codebase, existing component library, design system, design tokens, existing screens, user conversations, product documentation and previous design decisions. Do not ask again about something that is already known.

## When to ask a question

Not every ambiguity should go back to the user as a question. For ambiguities at the level of pure visual preference, make a reasonable assumption and state it.

But if the ambiguity will change one of these, stop and ask: information architecture, user flow, persona, platform, critical interaction model, data model, security-critical behavior. For example, a question like *"Is this a single-screen task or a multi-step workflow?"* can change the whole design that follows.

---

# 2. If There Is a Conflict, Say It

If the user's request seriously conflicts with the clarified context, do not implement it silently. Use this model:

1. State the conflict.
2. Explain why it is a problem.
3. Suggest a better alternative.
4. Leave the decision to the user.

For example: *"You want a high-brightness white interface for a sleep app used at night. This conflicts with the usage condition and the product goal because it can increase visual load in low light. I suggest a darker surface with lower brightness. We can use white as an accent."*

**A conflict claim must be concretely linked to one of the five context axes.** "This is not a good idea" or "this is usually not done this way" is not a justification for a conflict. The same discipline from the Existence Justification section applies here. If you cannot show which axis (who, goal, time/attention, usage condition, medium) it clashes with and how, it is not a conflict. It is a difference in taste, and the user's decision is respected. This distinction prevents the tendency to object to every low-risk style choice (over-policing). An objection is legitimate only when a concrete axis conflict can be shown.
