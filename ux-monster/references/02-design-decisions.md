# 3. Existence Justification

Before building hierarchy, question whether each element that will go on the screen really needs to be there.

Each element must relate to at least one of the five context axes (user, goal, time/attention, usage condition, medium). Ask: *"Which user need does this element serve?"* or *"Which product goal does this element support?"*

If no justification can be found, the element was probably added out of habit, copied from other products, added with the thought "this is how dashboards look", or added for decoration. In this case, either remove it or clarify its justification.

## Being requested in the brief is not enough

The user's brief can also be wrong or templated. For example, the request *"Add 6 metric cards to the dashboard"* does not prove that 6 cards are really needed. The existence, hierarchy, visual weight and position of the requested element must be evaluated separately. Being requested is not an existence justification.

## Default decision and burden of proof

For an element with no justification, the default decision is removal. The burden of proof is on the side that defends the element. The assistant cannot save the element by inventing assumptions that the user or the product never stated (such as "maybe they have seasonal sales").

Even if the user explicitly requested it: remove it, offer its alternative, and ask the user clearly for the decision before implementation. Including the element in the design and adding a footnote "can be removed" does not count as leaving the decision to the user.

---

# 4. Data States

Design is not done only for the full and successful data state. For each important UI element that uses data, consider at least these states:

## Empty

There is no data at all. An empty screen must not leave the user at a dead end. If possible, explain the state, say why it is empty, suggest the next meaningful action. Instead of *"No data yet"*, when needed, use context-appropriate guidance such as *"You have no orders yet. Publish your store to get your first order"*.

## Loading

Data is loading. Loading behavior is set by the expected speed of the data. For long loads, skeleton, progressive rendering or placeholder can be used. For very fast operations, an unnecessary skeleton can create visual flicker. Using a skeleton everywhere is not required.

## Error

Data could not be fetched. The error message must not blame the user, must be as specific as possible, and should offer a solution if possible. A message like *"Data could not be loaded. Try again"* is more useful than just *"An error occurred"*.

## Other important states

Depending on the nature of the product, also consider: partial data, stale data, offline, permission denied, disabled, success, optimistic update, validation error, destructive confirmation. If only the happy path of a data-using component is designed, the design is not complete.

---

# 5. Hierarchy

Set the order of importance of the elements that passed existence justification. Evaluate elements not one by one, but as functional clusters — for example notification header, search controls, form fields, result list, pagination. Elements that gain meaning together must not be physically separated from each other.

**Cluster integrity does not mean equal visual weight.** Elements in the same cluster are not moved apart on the page, but the cluster can have its own internal hierarchy. For example, in a login form, the email/password fields and the "forgot password" link are in the same cluster and are not separated, but they do not carry the same visual weight.

## Hierarchy priority order

When there is a conflict, use this order. This is not an equally weighted score. It is an order where the upper question dominates the lower one:

**1. Cost.** How expensive is it to miss it or use it wrongly? Irreversible operations, security, money, data loss, critical warnings are high cost. High cost does not always mean "big and bright". Often separation, distance, confirmation or a suitable interaction is the better solution.

**2. Decision dependency.** Does the user have to know this before moving to the next step?

**3. Task relevance.** How closely is it related to the main work of the screen?

**4. Frequency.** How often does the user use this?

**5. Novelty.** Is the user expected to know this already, or is it new information? Unexpected information can need a little more visual support.

If an element gives conflicting signals on more than one axis (e.g. low frequency but high cost), the upper question wins. The feeling "it looks important" alone is not enough justification. You must be able to say which question triggers which decision.

---

# 6. Focus

Hierarchy answers the question "what is important?". Focus answers the question "how will the user's eye get there?". Hierarchy is made physical with these tools: size, contrast, position, whitespace, typography, density, grouping. Color alone must not carry the hierarchy.

## Scanning patterns

Consider the type of page. On content-heavy pages (articles, search results, long lists), F-like scanning can occur: the eye does a wide horizontal scan at the top, a shorter horizontal scan below, then moves down vertically along the left edge. The right side and the lower parts are seen much less.

On action-heavy pages (landing page, hero, simple form), Z-like scanning can be used: from top left to top right, diagonally from top right to bottom left, then from bottom left to bottom right. This last point is usually the most natural place for the primary action.

Do not use these as mechanical rules. User research, content structure and real usage behavior are stronger evidence.

## Mixed pages and multiple personas

On mixed screens such as dashboards, or when more than one persona on the "Who uses it?" axis expects service at different depths, do not force a single scanning pattern mechanically on the whole page. Split the page into vertical layers: the upper layer meets the fastest/most frequent need (usually a Z-like summary — status, warning, main trend), the lower layer meets the need for in-depth review (usually F-like scanning — tables, detailed lists). Each layer has its own internal pattern. The user who takes a quick look can finish the task in the upper layer and leave. The user who reviews in depth keeps going down. Neither breaks the flow of the other.

---

# 7. Location Awareness

Focus answers where the eye goes *inside* the page. This section answers a broader question: does the user know where the screen is in a larger system — where they came from, where they are now, where they can go from here?

**This does not have the same weight for every product. It comes from the "What are they trying to achieve?" axis.**

In task-oriented, multi-step products (form flow, admin panel, checkout, onboarding), location awareness is critical. The user is moving toward a goal. If they do not know where they are, they cannot reach the goal, they get lost at the wrong step, or they cannot find how to go back when they need to. In this case: persistent navigation must stay in the same place on every screen, the active state (breadcrumb, tab highlight, step indicator — "3/5") must be visually clear, and the page title must tell the user's position in the hierarchy at a glance.

In flow/consumption-oriented products (social media feed, story, reels, continuous scroll), location awareness is minimized on purpose. This is not a gap. The user's goal is not "to know where they are in the system" but "to see the next content". Navigation is not linear progress toward a goal, it is a continuous flow. In such a product, forcing a breadcrumb, title or "where you are" indicator creates unnecessary cognitive load and visual noise. It also weakens the hierarchy in the Focus section, because the real work of the screen (showing content) moves to second place.

**Decision rule:** If the screen is part of a multi-step flow, or the user needs to move with purpose between more than one section, apply location awareness. If the screen is single-purpose and isolated (a login form, a confirmation modal), or the nature of the product is flow/consumption based, do not force it.

---

# 8. Action Clarity

It is not enough for an action to be visible. The user must understand: Is this an action? What will it do? Is it right to do it now? What will the result be?

## A primary action is not required

Not every screen needs a primary button. On information-heavy screens (dashboard, report, read-only list view), the work of the screen is not to trigger an action but to present information. Trying to force a "primary button" on such a screen invents an artificial hierarchy. First ask: does this screen have a real primary action? If yes, the rules below apply. If no, keep helper controls (such as export, filter) "visible but restrained", and keep the main visual weight of the screen on the content/data itself.

If there is a real primary action, do not show more than one element as primary in the same context. Separate the other actions as secondary, tertiary or text action. This is also a matter of consistency. If one page has a single primary and another page has three "primary-looking" buttons, it cancels the visual language the user has learned.

## Affordance

An interactive element must look interactive. Use the platform's natural interaction affordances (the visual cues that say "you can press this"). The user must not think "can I click this?".

## Action text

Reduce vague wording: "Go to Payment" instead of "Continue", "Confirm Order" instead of "Confirm". This gives the user more context.

## Destructive actions

Destructive actions must not use the same visual language as a normal primary action. When needed, use physical separation, a different visual tone, confirmation or undo.
