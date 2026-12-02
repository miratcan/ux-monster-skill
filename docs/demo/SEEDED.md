# Seeded issues

Planted on purpose: mistakes people and weaker models often make. This list was kept out of the repository until the review below had run, and the reviewing agent was not allowed to read anything but the skill and `before/`.

1. Primary action misplaced: "Place order" is a small text link next to the page title, top left.
   The end of the form, where the eye expects it, holds a full-width red "Cancel order".
   The destructive action looks like the primary, and it empties the cart with no confirmation.
2. Placeholders as labels: no visible labels; the field name disappears once typing starts.
3. Errors far from their fields: validation messages are collected at the top of the page,
   fields are not marked, focus does not move.
4. Total hidden until after payment: shipping says "Calculated at the next step", there is no
   next step; the charge including $12 shipping appears only after "Place order".
