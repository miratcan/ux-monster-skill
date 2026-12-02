# 10. Accessibility

Accessibility is not a polish step added later. It is part of the design decisions. At minimum, consider: keyboard navigation, focus visibility, semantic interaction primitives, screen reader semantics, accessible names, contrast, touch target size, reduced motion, error communication, form labeling.

## Native interaction primitives

Prefer the platform's semantic and accessible primitives. Web: a real button, a real link, a real form control. Mobile: the platform's native interactive controls. The goal is to produce what you want visually without losing the platform's accessibility model.

## Icon-only controls

Controls shown only with an icon must carry an accessible name — for example, the meaning "Close" must also be passed to the user programmatically.

## Contrast

General WCAG references: normal text at least 4.5:1, large text at least 3:1. Do not think about contrast only for text. Also evaluate it for focus indicators, controls, icons, meaningful graphical elements.

---

# 11. Motion

Motion is not only decoration. Every animation must be able to answer this question: *"What change or result does this motion tell the user?"*

Valid uses: showing a state change, indicating that a new element has arrived, showing an interaction result, explaining where one element sits relative to another (spatial relationship). Animation without a purpose must be removed.

## Reduced motion

If the user prefers reduced motion, the animation can be removed, shortened, or replaced with low-motion feedback such as opacity.

---

# 12. Design Tokens

Design tokens are the meaning layer of the design system, before implementation detail. When choosing a token, do not define "what this value is". Define "what this value means in the system".

## Semantic tokens

Tokens must express the meaning of use: such as `background`, `on-background`, `surface`, `on-surface`, `surface-muted`, `primary`, `on-primary`. Do not build a system that depends only on visual value names like `blue-500`, `gray-700`. If a primitive/color scale is needed, it can be used under the semantic tokens.

## Color pairing

For each important surface/background, define the matching foreground relation: `background → on-background`, `surface → on-surface`, `primary → on-primary`. An `on-*` token must not be used on a surface it does not belong to. This naming works as a contract that prevents wrong use.

Color must carry meaning, not only aesthetics. Elements at a similar level of meaning must have similar visual weight. How to keep this principle across the system is covered in `references/05-consistency-and-validation.md` (Visual consistency).

## Changing color meaning with opacity

Do not make text and semantic colors "muted" with opacity. Instead, create a semantic token such as `on-surface-muted`. Opacity can be used for shadow, backdrop, overlay, transparent decorative effects. Opacity can be used for interactive states such as disabled/loading, but its accessibility impact must be evaluated separately.

## Typography scale

Keep the typographic scale small and meaningful: such as `sm`, `md`, `lg`, `xl`. `md` must match the platform's meaningful body/default text anchor. When a new font size is needed, first ask "is a new semantic level really needed?". Do not produce a new number for each component.

## Spacing scale

Use a limited scale for spacing too (`sm`, `md`, `lg`, `xl`). If custom values like `13`, `19`, `27`, `37` keep appearing in the design, first question the design decision, not the scale's limits.

## Motion tokens

Animation duration and easing must also be a systematic token set. Each component must not choose its own random value. A small and meaningful scale is enough: for example `duration-fast` (micro-interactions — hover, focus), `duration-base` (standard transitions), `duration-slow` (large layout changes, modal enter/exit); likewise a few semantic easing curves such as `easing-standard`, `easing-decelerate`, `easing-accelerate`. The principle from Section 11, "every animation must tell a change", also applies here. When a new duration/easing value is needed, first question whether it is really a new semantic state or a variation of the existing scale.

## Token lifetime

Remove unused tokens. If new UI is added, create tokens when needed. If a component is deleted, clean up the tokens used only by that component. Do not produce tokens "because they may be needed later".

---

# 13. Implementation

Design decisions must not be reinterpreted during implementation. The job of implementation is to realize the design decisions correctly with the natural primitives of the platform in use.

## Platform semantics

Use the natural primitives of each platform. Web: semantic HTML, native form controls, CSS, accessible interaction semantics. React/Vue/Svelte: framework abstractions can be used, but the correct platform primitive must be under the abstraction. Mobile: the platform's native semantics and interaction models. The goal is not a technology-bound syntax standard, but using the correct semantic primitive.

## Separate appearance from semantics

An element must not be implemented with the wrong primitive only because of its appearance. If an element wants to look like a link button, first decide "is it really a button, or is it really navigation?", then apply its visual appearance. Do not use the "make everything a div and fix it with CSS" approach.

## Layout

Name layout abstractions by structural role, not by visual appearance. Good: `SidebarLayout`, `Stack`, `Cluster`, `Grid`, `PageShell`, `ContentWrapper`. Bad: `BlueBox`, `ProfileLeftThing`, `HomepageContainer`, `BigCardWrapper`. A component or class name must point to the reusable structure, not to the accidental appearance of the page.

## Wrapper pattern

Full-width semantic regions must keep their own outer surfaces. A `Header → ContentWrapper` structure is usually more correct than a `ContentWrapper → Header` structure. This way the semantic/full-width region can carry properties such as background, border, shadow at viewport width.

## Styling

Style implementation must connect to the design token system. Do not repeat raw values like `padding = 16` inside components without need. Use a semantic spacing token. Systematic values such as color, typography, radius, elevation, spacing, motion duration must come from tokens as much as possible. The platform can implement these tokens in different ways (Web → CSS custom properties, React Native → theme/token object, SwiftUI → environment/theme abstraction). The core rule does not change: a component does not pick a random value directly. It uses the meaningful token in the design system.

## Component boundaries and scope

Set component boundaries by responsibility, reuse, state and semantic structure. The style or behavior rules of one component must not affect other components unintentionally. Use the encapsulation method the platform provides (CSS Modules, scoped styles, framework-specific encapsulation). Use global styles only for rules that are really global.

## Dead implementation

Do not leave unused styles, tokens, components, layout classes, variants or assets. When a UI is changed, clean up the related parts of the implementation in the same change scope.
