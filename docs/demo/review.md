# Lumen Paper Co. checkout review

The checkout works against its own job: the big button at the end of the form cancels the order, paying hides in a small link, and paying charges more than the page shows.

**Scope:** One screen, the checkout step at `/before/`. The job: a shopper pays for the three items in the cart. Desktop at 1280×900 and mobile at 390×844, rendered in headless Chromium. States seen: default, empty submission (validation error), valid submission (success), Cancel order. Keyboard order and Enter-to-submit were tried. The page makes no network requests, so a failed payment or a server error could not be seen.

## Critical [Visual]: The full-width button at the end of the form cancels the order
The only button on the form is a destructive one, and it sits where the shopper expects to pay.
The button reads "Cancel order". It is full width, white on red `#c0392b`, and comes right after the CVC field. It is the heaviest element on the page at both widths. One click clears the form and shows "Your order was cancelled and your cart has been emptied." No confirmation appears and there is no undo.

![Mobile, full page: after the CVC field, the only button is a red "Cancel order"](shots/before-mobile-full.png)

*Mobile, 390px. After nine fields the shopper reaches a red "Cancel order". "Place order" is far above, under the title.*

![Desktop after clicking Cancel order: the form is cleared and a green box says the cart has been emptied](shots/before-cancel.png)

*One click on "Cancel order": no dialog, the fields are empty, and a green box confirms the cart was emptied.*

A shopper who has just typed their card details looks for the action at the end of the form. The one they find deletes the cart. The cart is the thing they came to pay for.
Remove "Cancel order". "Back to cart" already lets the shopper leave without paying, and no order exists yet to cancel.

## Critical [Interaction]: The card is charged $60.50 while the page only ever shows $48.50
The confirmation charges $12.00 of shipping that the shopper was never shown.
The summary shows Subtotal $48.50 and "Shipping: Calculated at the next step". There is no next step. A valid submission hides the form and prints "Order placed. Your card was charged $60.50 ($48.50 + $12.00 shipping)." The summary next to it still says shipping will be calculated later.

![After a valid submission: the summary still says shipping is calculated at the next step, the green box says $60.50 was charged](shots/before-success.png)

*The summary card still reads "Calculated at the next step". The message below it reports a $60.50 charge.*

The shopper agrees to pay without knowing the total. They learn the price after the money is gone.
Show shipping and the total in the summary before payment. Put the total on the pay button itself.

## High [Visual]: "Place order" is a small text link above the form
The action that finishes the job is styled and placed like navigation.
"Place order" is a 14px underlined link next to "← Back to cart", beside the page title. It measures 72×21px, under the 24px touch minimum. It sits above the form, so the shopper meets it before typing anything and has to scroll back up to use it. It is an `<a href="#">`, not a submit button, and the form has no submit button. Pressing Enter in a field does nothing.

![Desktop: "Place order" is an underlined link next to "Back to cart"; the red button is the only button](shots/before-desktop.png)

*Desktop. "Back to cart" and "Place order" share one line of 14px links. The red button is the only button.*

The shopper may not see "Place order" as the way to pay. Even if they do, they must scroll back up after the last field, and Enter does not submit.
Make paying a real submit button at the end of the form. It is the only primary action on the page. Leave "Back to cart" as the only link in the header area.

## Medium [Interaction]: Validation errors are a list at the top, not tied to fields
After a failed submission the shopper has to match each message to a field themselves.
An empty submission shows nine messages in one red box above the form. No field changes: no red border, no message under it, no `aria-invalid`. Focus stays on the "Place order" link. On mobile, the box pushes the payment fields below the fold.

![Mobile after an empty submission: nine messages in a red box, the fields below look unchanged](shots/before-mobile-errors.png)

*Mobile, 390px. Nine messages above the form. The fields below look exactly as before.*

With one mistake in a filled form, the shopper reads "Postal code is not valid" and then hunts for that field. A screen reader user is not taken to it.
Show each message under its own field and mark the field invalid. Move focus to the first invalid field.

## Medium [DOM]: Fields are named only by placeholders, which disappear on typing
Once a field is filled, nothing on the screen says what it is.
None of the nine inputs has a `<label>`. The only name is the placeholder, such as "MM / YY" or "Street and house number". The placeholder vanishes as soon as the shopper types.
On checkout the shopper checks the address and card before paying. With placeholders gone, "Bristol" and "BS1 4DJ" sit in two unlabelled boxes, and the expiry format hint is lost mid-entry.
Give each field a visible label above it. Keep the format hint ("MM / YY") as help text.

## Medium [Visual]: Field borders are too faint to see the fields
The input borders measure 1.99:1 against the white card. The minimum for a control edge is 3:1.
All nine inputs use border `#b9b8b1` on `#ffffff`.
In bright light or on a dim phone screen, the boxes blend into the card. The shopper sees grey placeholder text floating on white and cannot tell where each field starts.
Darken the field border token to reach at least 3:1.

## What holds
The order summary is clear and correct for what it lists. Three line items with quantities in a muted `× 2`, prices right-aligned, a hairline between rows. Subtotal $48.50 matches 28.00 + 14.00 + 6.50.
The field order follows the task. Contact, shipping, then payment, with `autocomplete` set on every field (`email`, `given-name`, `cc-number`, `cc-csc` and so on), so browsers can fill most of the form.
Text contrast passes everywhere it was measured. The muted grey `#6b6b66` is the lightest text and passes AA on both grounds.
The layout reflows at 390px with no sideways scroll. The summary drops below the form.

## Not checked
A failed payment and a slow payment. The page sends no request, so neither state exists to see.
Whether "Back to cart" and the logo lead anywhere. Both point to `#` in this demo.
The palette: white ground, light grey cards, one mid blue accent `#2c5f8a`. This is close to a common template default, but no brand material was available to judge it against. It does not block paying, so it was not graded.
A real user test. The fixes below are direct; none of them needs a test to confirm.

## Fix first
1. Remove "Cancel order" from the end of the form.
2. Show shipping and the total before payment, and put the total on the pay button.
3. Make paying a real submit button at the end of the form.
4. Tie each validation message to its field and move focus there.
5. Add visible labels and darken the field borders.

---

## Fixed / still there / new
All six findings are fixed in `/after/`, and the re-review found no new problem in the changed surface.

**Fix scope:** Critical + High + Medium, the default. The run was non-interactive, so the scope was not asked. The changed surface was rendered again at 1280×900 and 390×844. Empty submission, one bad field, Enter to submit, a double press on Pay and the success state were tried.

**Fixed**
- **Cancel order at the end of the form.** The button is gone. "← Back to cart" is the only way out, and it sits above the title at 32px tall.
- **$60.50 charged, $48.50 shown.** The summary lists Shipping $12.00 and a bold Total $60.50 before payment. The pay button reads "Pay $60.50". The confirmation repeats the same split. On a phone the summary moves above the form, so the total is seen before the first field.
- **Place order as a small link.** Paying is now a real `<button type="submit">` at the end of the form: full width, white on blue `#2c5f8a`. It is the only button on the page. Enter in any field submits. A second press while paying is ignored, and the button reads "Paying $60.50…".
- **Errors not tied to fields.** Each message sits under its own field, in red, with a 2px red border and `aria-invalid`. Focus moves to the first invalid field. A flagged field clears as soon as its value becomes valid.
- **Placeholder-only names.** All nine fields have a visible `<label>`. The expiry format and the security code hint stay as help text under the field.
- **Faint field borders.** The border token is now `#8a8983`. The walk reports no control edge under 3:1.

![Mobile after the fix: the total comes first, every field has a label, the form ends with a blue "Pay $60.50" button](shots/after-mobile-full.png)

*Mobile, 390px. Total $60.50 at the top, labels above every field, "Pay $60.50" as the last element of the form.*

![Mobile, one bad postal code after pressing Enter: the field has a red border, focus is on it, and the message sits right under it](shots/after-mobile-one-error.png)

*Enter pressed with "!" in Postal code. Focus lands on that field; the message is directly under it.*

![Desktop after paying: a green "Order placed" card next to the summary, which shows the same $60.50 total](shots/after-success.png)

*After paying. The confirmation and the summary show the same $60.50. "Back to cart" is gone.*

**Still there**
- The page title still reads "Checkout" after the order is placed. This is Low and outside the chosen scope.
- The palette was left as it was. It is still in "Not checked" for lack of brand material.
- A failed or slow payment still cannot be seen. The page sends no request; the 600ms pause only stands in for one.

**New:** none. The walk at both widths reports no text under AA, no control edge under 3:1, no target under 24px and no sideways scroll. The finish gate printed `GATE: PASS`.
