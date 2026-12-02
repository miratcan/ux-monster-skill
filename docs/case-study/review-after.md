# Fernbrook member dashboard: after the fixes

Scope chosen for the fix pass: High and Medium (the default). The Low finding was left as is. The same walk script ran against [`after/`](after/) with the same viewports, states and mocked API.

## Fixed: cancellation is consistent across the page
A cancellation now takes effect at the end of the period everywhere, and the page says so once, at the top.

After a successful cancel the top card still shows the Dec 6 shift. The schedule keeps both "Your shift" rows. Booking a broadfork for Dec 8 succeeds. The plot card keeps its details and adds "Released to the waitlist on January 1, 2027."

| Before | After |
|---|---|
| ![Before: top card says no upcoming shifts](shots/before/04-after-cancel-top.png) | ![After: banner at the top, next shift still shown](shots/after/04-after-cancel-top.png) |

*Before: "You have no upcoming shifts." After: one banner, "Your membership ends on January 1, 2027. Your watering shifts and tool bookings until then still count.", and the Dec 6 shift below it.*

## Fixed: a failed load shows only the error and a way out
`[hidden]` now wins over layout display rules. The notice has a "Try again" button.

| Before | After |
|---|---|
| ![Before: error above cards stuck on Loading](shots/before/08-load-error.png) | ![After: error with Try again, nothing else](shots/after/08-load-error.png) |

## Fixed: the tool hint describes stock until a date is chosen
Before a date: "1 in the shed. Pick a date to check availability." After a date: "N of M free on Sat, Dec 5", or "All 1 booked … Try another day." The induction requirement is a separate condition next to the form.

| Before | After |
|---|---|
| ![Before: "Induction required. 1 available." in the hint](shots/before/02-booking-hint.png) | ![After: stock in the hint, induction as a condition](shots/after/02-booking-hint.png) |

`data.json` gained a `toolReservations` list and `member.inductions` to stand in for the availability and induction endpoints that do not exist yet.

## Fixed: control borders read at 4.41:1
Form controls and neutral buttons use a new `--border-control` token (`#7D786A`), 4.41:1 on the card and 4.01:1 on the page background. Card borders stay decorative.

## Fixed: mobile puts the member's own shifts and the news first
At 390px "Only my shifts" starts checked, so the schedule shows two rows instead of seven. A "Latest from the coordinators" card with the pinned and newest titles sits directly under the plot card.

| | Before | After |
|---|---|---|
| Watering schedule height | 908px | 382px |
| First announcement title | 2468px | 1009px |
| Page height | 4318px | 4030px |

![After: mobile, full page](shots/after/05-mobile-full.png)
*Two "Your shift" rows, and the "Main water line shut off" title right under the plot card.*

## Still there
- An empty announcements list still renders as a bare heading (Low, out of the chosen scope). The new news card hides itself when there is nothing to show.

## New
- "Book tool" is now 12 Tab presses from the top instead of 9. The news card adds three links. Accepted: they are content links, and the skip link still jumps past the header.
