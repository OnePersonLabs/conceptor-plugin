# Project summary: makerspace booking and membership app

This summary replaces the conversation from 2025-02-10 to 2025-06-08. The owner runs a volunteer-run makerspace in a rented unit, and we are building its new booking and membership app. The owner's decisions below are firm unless marked open. Most come from outside constraints: the fire certificate, the insurer, the landlord, the alarm contract, the fire officer, the safeguarding lead, the council grant, the neighbours, the AGM promise and the treasurer. Keep the reasons, because they decide edge cases. Refer to people by role; don't guess pronouns.

## Guiding style (from the owner)
- **Keep it boring.** Nothing clever, nothing the committee will ring the owner about. The machine enforces rules rather than people arguing ("I'd rather argue with a computer than with Gareth").
- **Plain website plus email only.** No push notifications, no installable app, no service worker. It must work on old, small and cracked phones.
- **Hard limits are refused, not warned.** "Warnings get clicked past."
- **Show the reason** where a rule blocks something (for example, the noise curfew on the booking page), so nobody thinks it's a bug.

## Headcount: 30 max (fire certificate)
- At most **30 people inside at any moment**: members, volunteers, visitors, kids and **class attendees** (no classroom exemption; a full class on a busy Saturday can turn the reader red, and that is correct).
- The **live tally from taps is the truth**. Everyone taps in and out, and nobody edits the count by hand.
- At the limit the **entry reader goes red** for the next person.
- **Every non-cardholder** gets a **temporary pass on the front-desk tablet on arrival**. No pass, not inside.
- **Guests:** up to **two per member**, **registered in the app the day before** (names only), so desk passes take seconds.
- **Second reader by the exit** for tapping out. I still owe the owner a note on the hardware it needs.
- Volunteers count and tap in. Under-16s with a parent count separately.
- Open: the cleaners' Monday-morning visit should presumably count via their fob tap. Confirm before assuming.

## Hours, closing and alarm
- The alarm **auto-arms at 22:15**, fixed by contract. Each false callout costs £90. Don't move it.
- **Everyone out and tapped off by 22:00 sharp.** A **polite nag at 21:45**.
- **Member card hours: 08:00–22:00, every day, all year.** These are shown on the login page.
- **Cleaning firm:** a weekly once-over on **Monday mornings before opening**, replacing the volunteer rota (people kept skipping the toilets). Take cleaning off the rota screen; the toilets are on the firm's checklist, not in the app. **One special fob** opens the door and **unsets the alarm on Mondays 06:00–08:00 only**. It lives in their van. (I claimed the alarm firm will see a "normal unset"; that is unverified, so check it.)
- **Keyholder opening checklist, first item:** clear the print beds, bin the spaghetti, note any failure in the log. The person who opens ticks it, so the log shows it was done.
- Open: keyholder access outside 08:00–22:00 is undefined. Ask first.

## Hot work, power and noise
- **Hot work:** the safety officer requires a 30-minute fire watch after any spark-making work. **Nothing spark-making may finish after 21:00.** The calendar **doesn't offer** later slots.
- **Electrical supply (landlord):** the supply can't feed two heavy loads at once and the main breaker trips. **One more trip and we pay for the landlord's electrician.** I don't touch the wiring.
- **Quiet-power evenings: Monday and Thursday from 18:00.** The **welding bay is shut** then and shows greyed on the calendar. These evenings are **the only window when anything on a 32 A socket other than the welder may be switched on**; once on, it can **run through till morning**. The rule is also shown on the equipment page so techs see it when switching things on.
- **Welding bay:** **90-minute slots**, **eight a day back to back from 09:00** (09:00, 10:30, 12:00, 13:30, 15:00, 16:30, 18:00, 19:30), with the last finishing at 21:00. It **requires the welding ticket**. On Mon/Thu the 18:00 and 19:30 slots are blocked.
- The old open item (welder never alongside another heavy load) is now largely handled by these time windows. Still ask whether other non-32 A power-hungry kit needs a pool before inventing one.
- **Kiln:** on the 32 A socket by the back door. **Standing booking for the ceramics group, Monday and Thursday at 18:30.** **£12 per firing, split by shelf space.**
- **Bench sockets all drop at 22:00 on a timer.** The **filament farm row is wired out of the timer** so long prints survive. Note this on the equipment page.
- **3D prints may run overnight after closing.** The printers sit in the steel cabinet and the committee agreed. Print jobs are exempt from the closing rule; people are not.
- **Noise (flat upstairs complained twice): no planer, thicknesser or router after 20:00.** The calendar blocks them and the booking page shows the reason.
- **Neighbour complaints:** a short desk-tablet form recording **when, what was running, and who took it**. The **chair reads them monthly**. The owner did not ask for more fields; the wording is the owner's.

## Woodshop extractor (fire officer)
- The extractor clears **only two ducts at once**. A third risks a **dust explosion**. **At most two pool machines run at once**, and the **third booking is refused**.
- The pool is **bandsaw, table saw, planer and mitre saw**. The rule is that **anything throwing sawdust goes in the pool**, so the thicknesser and router presumably belong in it too. Techs add machines. The reason is airflow, not sawdust generally.
- **Filters are swapped every 200 hours of use**, summed from the woodshop readers. The **tech gets an alert at 180 hours**. Clogged filters nearly failed an inspection. Show the counter on the equipment page.

## Equipment
- Each machine has **one "category" field**, which decides both its calendar row and its pool. Open: one category means one pool per machine. Raise this with the owner rather than adding a second field.
- **Each machine reader keeps a run-time counter** (tap-on to tap-off), shown per machine on the **equipment admin page**.
- **Machine status:** only **techs** mark machines out of order or back in service. Desk volunteers get a **"report fault"** button.
- **Laser / engraver:** **nothing containing chlorine** (PVC, vinyl, some faux leathers) because of acid gas, lung hazard and a ruined £400 lens. Show this prominently. **Only sheet bought from our own shelves goes under the beam; no bring-your-own.** The **material choice is a dropdown fed from the stock records**, with no free text. "If we sold it, we know what it is." This means the stock records must be accurate.
- **Resin printers:** two, in the **vented cabinet by the back door** (shown as its own location on the equipment page). **Only store resin goes in them.** Their fumes are dangerous.
- **Hazardous waste** (cured slops, dirty alcohol) is collected **quarterly at £60 a time**. The **tech gets a reminder two weeks before** so the drum is ready.

## Joining, accounts, identity
- **The join form holds only what runs the membership. No marketing or newsletter consent box**, deliberately, after past complaints.
- **Required fields:** name, **email** (must be **verified before the first booking**; no verified address, no bookings, because that is how safety notices are known to land), **date of birth** (the only source for junior status, with a short line explaining why), **emergency contact name and number** (forgiving format), and **home address: first line, town and postcode, all three required**. Plain boxes are fine; I asked about a postcode lookup and got no answer.
- **The only optional boxes** are **pronouns** and **"who sent you"**, which takes another member's **member number**. Keep it small and clearly optional.
- **Council grant:** **at least 60% of our people must live inside the borough**, checked by the council **quarterly from postcode districts**. The app should be able to compute this. Open: whether juniors count.
- **Walkround:** a 20-minute tour with a volunteer before a card is switched on, **no exceptions**. A new **"guide" role** (the tour volunteers) sees the **list of joiners still waiting** and **ticks them off, which activates the card**. Desk volunteers don't do this.
- **Tour nudge:** joiners still not shown round **after three days** get **one nudge email with the next two tour dates**. This means tour dates must exist in the app.
- **Login:** email plus password, minimum 10 characters. No magic links or social sign-in.
- **Lapsed accounts are deactivated, never deleted**, because tickets hang off them.
- **Lost card:** reported from the member's profile, and the **old card dies instantly**. The **replacement costs £5 at the desk, by card**.
- **Door tags:** cheap **125 kHz proximity tags** (about 400 blanks). They can be cloned, but the owner decided on cost. Don't re-argue it.
- **Door controller logs refused taps as well as good ones**, with the reason: outside hours, dead card, or unknown tag.
- **If a card reported lost is tried at the door, the keyholder on shift is alerted immediately.** This needs a way to know who is on shift. I still need to check what the controller sends on a refusal.
- **Bounced email:** the account is **frozen for new bookings** until the address is fixed at the desk or in the profile. I still need to check how the mail provider reports bounces.

## Juniors (insurer and safeguarding; not negotiable)
- **Under 16:** inside only with **their own parent or guardian alongside**.
- **Under 18:** never runs the **table saw or lathe**. This is enforced structurally: **juniors get only junior ticket types (hand tools, soldering, 3D printers, sewing machines; nothing with a spinning blade)**, so a saw or lathe ticket can't be issued at all. "No ticket, no machine." The resin ticket is not in the junior list.
- **A junior can't hold a booking.** The **parent books**, and the session **won't start unless that parent is tapped in**.
- **Junior profiles hang off the parent's account, with no login and no contact details of their own.** There must be **zero direct line from us to a child** (safeguarding lead). The profile has a name, DOB and **relationship to the account holder chosen from a fixed dropdown: parent, legal guardian, or other relative**.
- **Everything the system would send a junior goes to the account holder's inbox instead**: confirmations, nags, all of it.
- **Nothing identifying a junior is visible beyond staff and that child's own parent.** Shared views (desk tablet, class lists and so on) say **"Junior"** only. I owe a sweep of every shared view.
- **Saturday junior club (ages 11–15):** **for those sessions only, the club lead stands in for the parent.** The insurer agreed this in writing. **Any adult left in charge of somebody else's child needs a current DBS check, with no grace period.** DBS status is recorded on the person's record (approved).
- Open, to raise with the owner: does an "other relative" count as the accompanying adult under the insurer's "parent or guardian" rule, or are they "in charge of somebody else's child" and so need DBS? Also, do desk volunteers count as "staff" for seeing junior names?

## Training, tickets, competence
- Each sign-off is a **"ticket"** (the on-screen word too), storing **trainee, trainer, machine and date**. Tickets are findable by member name.
- **Kept 6 years after the fact.** No cleanup or retention logic touches them.
- **Away from a machine for a year means a trainer re-check.** **The 12-month clock restarts only when the machine's reader sees the member's card during their slot.** Booking alone does nothing.
- **Separate resin ("vat") ticket** covering gloves, the wash station and the spill kit. The ordinary 3D ticket doesn't include it, and different people are trained on each.

## Booking
- Slots in the app, **default 1 hour**, with **length set per machine** by techs (the welding bay is 90 minutes).
- **Up to 14 days ahead; at most 3 future bookings.**
- **One reminder email, 24 hours before the slot.** Two felt like nagging.
- Pools, the hot-work cutoff, quiet-power evenings, the noise curfew, junior rules, ticket and competence checks, email verification and bounce freeze all apply.

## Classes and events
- Structured entries with **host, date and seat count**. Hosts are unpaid volunteers. **Hosts set their own seat count** when creating the class (field labelled plainly, e.g. "Seats").
- **Seats are paid when reserved**, because of no-shows.
- **Cancellation:** **at least 48 hours ahead means a refund to the card it came from**. Later than that, no refund, because the host has already bought materials. Never ask for bank details.
- **Each host sees what their own classes brought in, on their own page.** They never see other classes, and it is never on shared screens.

## Money
- **No cash anywhere.**
- **Card payments go through the processor's hosted page.** We never see or store card numbers, only references.
- **We never take money without the person pressing a button at that moment. No charging saved details, ever** (after a dispute with the bank). Subs are therefore **a standing order or a monthly pay button**.
- **Standing order:** set up by the member quoting their **member number**. The **treasurer matches them off the statement on Mondays**. The app does not confirm these.
- **Plans (exactly three):** **Standard £30/month** (promised at the AGM not to rise this year; not a setting); **Hardship £15** with identical rights; **Family £45** (two adults plus their own kids).
- **Hardship privacy:** who is on hardship stays **between them and the treasurer**. It must **never appear or be hinted at** anywhere another person could look. Remove the plan column from the member list; the owner doesn't want to see it either. Watch for indirect leaks such as amounts, badges or sorting.
- **Lockers:** **20 along the back wall**, rented **monthly, first come first served**. A **£3 storage add-on on top of the sub**, shown as **its own line on the monthly pay screen** and **included in the standing order amount members are told**. **Combination codes are stored encrypted** and visible **only to the renter and techs**, not desk volunteers. The UI has a reveal button.
- **Store cupboard:** sold at **cost + 10%**, with the shelf price shown already calculated. **Filament is sold by the gram** from the scale by the printers; the app computes the price, rounded to the penny.
- **In-app balance** topped up by card; store purchases come off it. **Refund rules for the balance are still deferred.**
- **Referrals:** when a joiner names an existing member's number, **both get £5 store balance**. **On the 1st of each month the treasurer gets a list of the £5 credits issued**, to check against store balances.
- **Tool library deposit:** a **£40 hold on the card (not a charge)**, released on return and handled by the processor. Open: what happens if a tool isn't returned, given the "no taking money without a button press" rule.

## Tool library
- **Hand tools** go home for **up to 7 days**. **Power tools stay in the building**.
- **The desk photographs each tool going out and coming back.** The photos sit **on the loan record**, not the member profile.

## Safety incidents
- Every incident, accident and near miss is logged **within 24 hours**, recording **who, which machine, what happened, and what we changed**. **"What we changed" is required**, because the safety officer answers the insurer's renewal questionnaire (corrective action per accident) straight from the log. Sample incidents go only in a test/dev database, never the live one.
- The **paper accident book is retired, not destroyed**. Never suggest throwing it away.
- **The injured person's name and any medical detail are visible only to the safety officer and the chair**. Everyone else sees a blanked version.

## Roles
- **Desk volunteer, guide, keyholder, trainer, tech, treasurer, safety officer, chair, club lead** (junior club; needs current DBS), plus **class host**. One person can hold several.
- **The committee is not a role in the app.**

## Email
- All mail **from hello@ our domain**, with replies to the shared inbox.
- Members can switch off each kind of message, **except urgent safety notices**, which reach everyone (for juniors, via the account holder).

## Infrastructure
- **SQLite**, one file beside the code on one small rented server. Don't suggest Postgres.
- **Nightly snapshot** to the hosting provider's **object-lock vault, 30-day retention**. I write the job and give the owner the place for the vault credentials; the owner enters them. Backups are not the 6-year ticket archive.

## Open items and next steps
1. Nightly backup job plus credential hand-off.
2. Exit-reader hardware note.
3. Sweep all shared views for junior identifiers and any hint of hardship status.
4. Check the door controller's refusal output (lost-card alert) and the mail provider's bounce reporting.
5. Ask the owner: "other relative" versus the parent/guardian rule and DBS; whether desk volunteers count as "staff" for junior names; whether juniors count toward the 60% borough figure; whether cleaners tap into the tally; whether thicknesser and router go in the woodshop pool; non-returned loans versus the deposit hold; whether resin printers run overnight and which socket row they are on; whether a non-32 A heavy-load pool is needed.
6. Refund rules for the top-up balance (deferred). Keyholder out-of-hours access (undefined).