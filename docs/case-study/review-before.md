# Fernbrook member dashboard review

The happy path is solid, but the page stops telling the truth once state changes: after a cancellation, after a failed load, and when a list is empty.

**Scope:** One screen, the member dashboard of a fictional community garden. Jobs walked: check my next shift, read garden news, book a tool, cancel membership. Viewports: desktop 1280×900 and mobile 390×844. States tried: full data, empty lists, data load failure, booking API failure, successful cancellation. Rendered in headless Chromium with mocked API responses; contrast, positions and keyboard steps were measured by [`tools/walk-case.py`](../../tools/walk-case.py).

The page under review was written by a fresh Claude agent from a plain product brief, with no skill loaded. It is the baseline, not a strawman.

## High [Interaction]: After cancelling, the dashboard tells three different stories
The member is still active until January 1, but half the page acts as if she is already gone.

The walk cancelled the membership through the dialog with the API returning success. The top card now says "You have no upcoming shifts." The schedule below still marks Dec 6 and Dec 16 as "Your shift". The booking form stays enabled, then answers "Tool booking is not available for cancelled memberships." The membership card says "You keep access until January 1, 2027."

![Full page after a successful cancellation](shots/before/04-after-cancel-full.png)
*Top card: no upcoming shifts. Schedule: two green "Your shift" rows. Bottom notice: access until January 1, 2027.*

Dana reads the top card first and has a shift in four days. If she believes it, the greenhouse goes unwatered on Dec 6. If she believes the bottom notice, she gets refused when she books a tool.

**Work:** Treat a cancellation as effective at the end of the period, everywhere. Until then, keep shifts and booking active. Say it once, at the top: "Your membership ends on January 1, 2027. Your shifts until then still count."

## Medium [Visual]: A failed load shows the error above a dashboard that never finishes loading
The error message is right, but the page underneath contradicts it.

With `data.json` unreachable, the red notice "We couldn't load your dashboard" appears. Below it, all six cards stay on "Loading…" and the booking form looks usable. The script sets `hidden` on the dashboard, but `.layout { display: grid }` overrides the attribute.

![Load failure](shots/before/08-load-error.png)
*Red notice at the top; under it "Loading…" in every card and an active "Book tool" button.*

The member cannot tell whether to wait or refresh, and a form that cannot work invites input.

**Work:** Make `[hidden]` win over layout display rules. Replace the dashboard with the notice and a "Try again" button.

## Medium [DOM]: The tool hint states stock, not availability
"1 available" reads as a promise for the chosen date. The page never checks one.

Choosing "Electric tiller" shows "Corded 1200 W tiller. Extension cord included. Induction required. 1 available." The number is the static `quantity` from the catalog. It appears before a date is picked and does not change with the date. "Induction required" is shown as plain description text; nothing asks whether the member has done it.

![Booking form with the tiller selected](shots/before/02-booking-hint.png)
*"Induction required. 1 available." under the tool field; the date field is still empty.*

A member books the only tiller for Saturday, believing it is free, and learns otherwise at the shed.

**Work:** Say "1 in the shed" until a date is chosen. After a date, show availability for that day. Show the induction requirement as a condition next to the button, not inside the description.

Confidence: medium. The availability rule lives on a server that does not exist yet.

## Medium [Visual]: Form fields barely separate from the card
The field borders are 1.42:1 against the white card. Boundaries that identify a control need 3:1 (WCAG 1.4.11).

Measured on `#tool-select` and `#booking-date`: border `#DCD8CC` on `#FFFFFF`. In the render the date field is mostly recognizable by its placeholder text.

![Booking form](shots/before/02-booking-hint.png)
*Tool and date fields are outlined in a pale beige line close to the card color.*

Members use this outdoors, on phones, in daylight. That is where a 1.42:1 edge disappears first.

**Work:** Give controls their own border token at 3:1 or more against the card, separate from the decorative card border.

## Medium [Visual]: On mobile, news that changes what members do sits three screens down
The schedule of other members' shifts fills more than a screen before the member reaches tools and news.

At 390px the page is 4318px tall. The watering schedule runs from 1009px to 1917px; five of its seven rows belong to other people, and "Only my shifts" is off by default. Announcements start at 2468px. One of them says outdoor spigots 1–5 are shut off, while the plot card at the top still says "Water: Spigot 3, approx. 10 m away".

![Mobile, first screen](shots/before/05-mobile.png)
*First screen: next shift and the plot card, with "Water: Spigot 3". The shut-off notice is about three screens further down.*

The member's own shift is already in the top card. The full rota matters when swapping shifts, which is occasional. The shut-off changes how she waters this week.

**Work:** On mobile, show only the member's shifts by default with a "Show full rota" control. Put the pinned and newest announcement titles directly under the top cards.

Confidence: medium. How often members swap shifts is not known.

## Low [Visual]: An empty announcements list renders as a bare heading
With no announcements, the card shows its title and nothing else.

![Empty announcements](shots/before/07-empty-announcements.png)
*"Announcements" heading over an empty white card.*

**Work:** "No announcements right now. Coordinators post updates here."

## What holds
- A skip link is the first focusable element. The "Book tool" button is reached in 9 Tab presses.
- Buttons and form controls are at least 44px tall. The focus ring is a 3px blue outline.
- A failed booking keeps the form filled and says "We couldn't save your booking. Please try again in a moment."
- Cancelling requires a checkbox that names the plot ("I understand my plot B-14 will be released"), shows the refund policy and offers "Keep membership" next to the destructive button (`03-cancel-dialog.png`).
- No horizontal scroll at 390px. The next shift is the first card on both viewports.

## Not checked
- Screen reader output and the visual focus order beyond Tab count.
- Server-side booking rules, double booking across members, and the induction rule. There is no backend.
- Slow network: the local server answers instantly, so the "Loading…" state was only seen in the failure case.

## Fix first
1. Make cancellation consistent: active until the end date, stated once at the top.
2. Replace the dashboard with the error and a retry when data fails to load.
3. Make the tool hint about availability for the chosen date, with induction as a condition.
4. Raise control borders to 3:1.
