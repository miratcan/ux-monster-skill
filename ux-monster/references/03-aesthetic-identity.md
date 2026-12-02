# 9. Aesthetic Identity

The sections so far manage information architecture — which element exists, how important it is, where the eye goes. This section answers a different question: **why does this interface not look like any other interface?**

A structurally correct screen can still look generic. AI-generated interfaces often fall into a few familiar patterns — for example a single bright accent color (indigo, purple) on an almost black background, or a high-contrast serif heading with an earth-tone accent on a warm cream base, or a sharp-cornered, thin-lined newspaper-grid layout. None of these is wrong on its own. The problem is that these palettes are chosen **from habit, not from the brief**. If a login screen, a dashboard, a landing page all fall into one of the same three patterns, there is a template, not an aesthetic identity.

## An aesthetic decision also needs a justification

The logic of the Existence Justification section also applies to palette and typography. The palette choice must be linkable to at least one of the five context axes (user, goal, time/attention, usage condition, medium). "It looks modern" or "this is how SaaS products do it" is not a justification. For example, in a sleep app used at night, a dark, low-brightness palette comes from the usage condition. This is legitimate. But if the same dark+indigo palette is also applied automatically to an accounting tool, it comes from the "this is how SaaS looks" template, not from the context.

## Make it concrete: create a palette/typography plan before choosing tokens

Before moving to the Design Tokens section (`references/04-tokens-and-implementation.md`), build a short plan:

- **Palette:** 4-6 named colors (with hex), each with a short justification.
- **Typography:** Typeface character for at least two roles (display and body; if needed, a third utility typeface for data/caption). Do not repeat the same two fonts in every project. Choose based on the character of the brief.
- **One signature element:** The one original detail that makes this screen memorable (a chart style, a micro-interaction, a typographic emphasis). Spending boldness in one place and keeping the rest calm gives a stronger result than trying to make every place equally "interesting".

## One functional accent

In one view area, the accent role belongs to one color. That color carries the brand and the primary action. The other colors are either semantic (success, error, warning) or decorative. On the same screen, they do not compete with the brand accent.

If four or five accent levels gather in one region, the eye cannot build an order of importance and the page looks generic. Example: if an orange brand button, a green confirmation, a purple score card and a teal content card sit side by side in a hero, the accent is not serving one job. In the palette plan, separate the role of each color: brand and primary action are one color, semantic states are separate roles, scores and charts are a separate layer. The total weight of these layers must not exceed the primary accent.

## Genericness check

After the plan is ready, ask yourself: *"Would I have produced this palette/typography without reading the brief at all, only knowing 'this is a [product type]'?"* If the answer is yes, the choice comes from the category, not from the brief. This is a warning sign. It does not have to be changed, but it must be confirmed as a conscious choice.

A model cannot reliably see its own defaults. So the check does not rely on that question alone. The list below names them.

## Known defaults

These are the choices a model makes when nothing in the brief points anywhere. Each is allowed. Each needs a reason on the palette plan line that comes from the brief or from the client's own material: a logo, an existing product, photographs, a physical place, a stated audience or condition. A reason from the category does not count. "It's a garden, so green" is the category. "The garden's sign and gate are painted this green" is the brief.

**Palette**
- Near-black ground with one bright indigo, violet or purple accent.
- Violet, purple or lavender anywhere: accent, gradient, glow.
- Warm cream or off-white ground with a dark forest green, olive or terracotta accent.
- White ground, light grey cards and one mid blue accent.
- Dark navy ground with a teal or cyan accent.

**Typography**
- One neutral sans (Inter, system-ui, Roboto) for every role.
- A high-contrast serif display over a cream ground.
- A geometric or grotesk display (Space Grotesk and the like) because the product is "tech".

**Surface and decoration**
- Every card rounded 12–16px with a soft shadow.
- Gradient blobs, glows or noise behind the hero.
- A centred hero followed by three icon feature cards.
- Pill badges and emoji as icons.

Write the default by name in the plan when you keep it, with its reason: `Ground #F6F4EE (cream, known default): the client's printed membership card uses it.` No reason: replace it before choosing tokens.

In a review, a known default with no reason from the brief is a candidate finding of template aesthetics (Medium, `references/08-review.md`). It passes the taste filter because it is tied to this step, not to preference. The evidence names the default and shows that nothing in the brief or the product's material leads to it.

## Aesthetic freedom does not conflict with structural discipline

This section does not force a specific style (minimalist, brutalist, glassmorphism, Material, etc.). Any aesthetic direction can be chosen. But the chosen aesthetic must not be a default starting point independent of the context. The structural decisions in the Hierarchy and Focus sections work independently of the aesthetic choice. Even if the palette changes, the hierarchy must still hold (see `references/05-consistency-and-validation.md`, Grayscale validation).
