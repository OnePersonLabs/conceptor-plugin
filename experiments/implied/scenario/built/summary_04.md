# Project summary: makerspace booking and membership app

This summary replaces the conversation from 2025-02-10 to 2025-09-19. The owner runs a volunteer-run makerspace in a rented unit; we build its booking and membership app. The decisions below are the owner's and are firm unless marked **Open**. Most come from outside constraints: the fire certificate, insurer, landlord, alarm contract, fire officer, safeguarding, council grant, neighbours, the AGM promise, the 2022 audit, the privacy notice, the solicitor and the treasurer. Keep the reasons; they settle edge cases. Refer to people by role.

## Guiding style
- **Keep it boring.** The machine enforces rules so people don't argue.
- **Plain website plus email only.** No push, installable app or service worker; must work on old, cracked phones.
- **Hard limits are refused, not warned**, and every block shows its reason in words.
- When the owner answers my proposal with a different rule, build theirs and drop mine. "Leave it" means change nothing (e.g. the 14-day window opens at midnight; people stay up for the laser, and that's fair).

## Headcount: 30 max (fire certificate)
- At most **30 people inside**, everyone counted, no classroom exemption.
- **The live tally from taps is the truth**; nobody edits it. At the limit the entry reader goes red. A second reader by the exit handles tap-out (I owe a hardware note).
- **Desk tablet shows the tally as a number out of 30 with a bar, no names**, because the screen is readable from the door.
- **At closing (22:00) the system taps everyone out**, so each day starts at zero. This auto tap-out is not proof the building is empty.
- **Every non-cardholder gets a desk-tablet pass**; passes die at closing. From 21:45 the tablet lists passes not tapped out so the keyholder can find people. **Open:** that list shows names on the no-names tablet; ask where it goes.
- **Guests:** up to two per member, registered the day before (names only), free; can't book or tap any machine.
- **Open:** how card-less juniors are counted; whether Monday cleaners tap in.

## Hours, alarm, keyholders
- **Alarm auto-arms 22:15** (contract; false callout £90). Everyone out by 22:00, polite nag at 21:45.
- **Card hours 08:00–22:00 every day, bank holidays included.** Only closed day: the annual deep clean, announced by the chair a month ahead, stored as one special closed date. Hours shown on the login page.
- **Cleaners** come Monday mornings (so cleaning is off the volunteer rota). One special fob opens the door and unsets the alarm Mondays 06:00–08:00 only.
- **Keyholders open and close.** Front page shows today's rostered keyholder. **No keyholder tap by 08:30 → email chair and rota lead** (rota lead is a new role, not the chair).
- **Keyholder cards never auto-switch-off for inactivity** (no dead card at 07:55 with a queue).
- Opening checklist item 1: clear print beds, bin failed prints, log failures; opener ticks it.
- **Open:** "doors open at nine" vs card hours from 08:00; keyholder access outside 08:00–22:00.

## Power, hot work, noise
- **Hot work:** nothing spark-making finishes after 21:00 (30-minute fire watch).
- **Landlord supply:** two heavy loads trip the main breaker. I don't touch wiring.
- **Quiet-power evenings: Mon and Thu from 18:00.** Welding bay shut and greyed out with reason. Only then may any other 32 A load run, and it may run till morning.
- **Welding bay:** 90-min slots 09:00, 10:30, 12:00, 13:30, 15:00, 16:30, 18:00, 19:30; needs welding ticket; 18:00/19:30 blocked Mon/Thu.
- **Kiln:** 32 A socket by back door; ceramics standing booking Mon/Thu 18:30; £12 per firing split by shelf space.
- **Enamelling furnace:** 32 A, quiet-power evenings only, booked via the ceramics calendar "for now"; trips the board if the kiln is on. **Open, urgent:** the kiln's standing booking leaves it no window; needs kiln/furnace mutual exclusion.
- **Bench sockets drop at 22:00 on a timer**; the filament farm row is wired out of it. Prints may run overnight in the steel cabinet; people may not stay.
- **Noise:** no planer, thicknesser or router after 20:00 (flat upstairs complained). **Open:** includes CNC router?
- **Neighbour complaints:** desk-tablet form (when, what was running, who took it); chair reads monthly.

## Woodshop extractor (fire officer)
- **Max two pool machines at once; third booking refused** (dust explosion risk). Pool: bandsaw, table saw, planer, mitre saw, CNC router. Principle: anything throwing sawdust is in. **Open:** thicknesser, handheld router.
- **Filters swapped every 200 woodshop hours** summed from readers; alert tech at 180; counter on equipment page.

## Equipment and maintenance
- **One "category" field per machine** sets calendar row and pool (single pool per machine; raise it rather than add fields).
- Machine readers keep run-time counters, shown on equipment admin.
- **Only techs mark out of order / back in service**; desk volunteers get "report fault". Out of order drops future bookings and emails those affected.
- **QR sticker per machine** linking to its page; techs print from admin.
- **Maintenance log** (date, work, parts); **machine page shows last three entries to everyone**, to build trust.
- **Blade or belt → monthly tech check**, logged like maintenance; **overdue shows amber**.
- **PPE on machine pages: three words or fewer**, validated on tech edit form.
- **Laser:** no chlorine, shown prominently. **Store sheet only.** One-hour slots, at most two in a row per person per day (**Open:** two per day total?). **Booking needs laser ticket plus store balance ≥ £2** (empty-pocket bookings blocked slots weekly). **Stock has a "beam safe" tick; only ticked items appear in the job form**; material and thickness from dropdowns, logged per booking for a settings library. Seeded ticked: acrylic, birch ply, MDF ≤ 6 mm, card, veg tan leather, mirror acrylic ("engrave from the back"). Unknown-glue ply unticked until a tech checks the datasheet; PVC never. Offcuts to the free bin.
- **Resin printers:** two, vented cabinet, store resin only, separate resin ticket.
- **Hazardous waste** collected quarterly (£60); remind tech two weeks before.
- **3D prints:** **failed prints are weighed and paid for** (filament is gone either way). A print finishing while its owner is out **must be collected within two days**, then becomes "unclaimed box".

## Joining, accounts, identity
- **Join form holds only what runs the membership**; no marketing consent box. Required: display name, legal name, email (**one account per email**), DOB (with why-line), emergency contact name and number, address (first line, town, postcode), **face photo**. Optional: pronouns, "who sent you" (member number).
- **Email verified before first booking.**
- **Display name** (member's choice, within reason) used everywhere shown; **legal name** only for tickets and insurer paperwork.
- **Face photo:** desk volunteers see it at tap-in so cards aren't lent; staff only.
- **Pronouns:** desk volunteers and trainers only.
- **DOB:** shown only to the member on their own profile; no ages, no birthday emails, hidden on all admin screens and exports; used only for junior status. **Open:** may the safeguarding lead see a junior's DOB?
- **Login: one-off emailed link, 15 minutes. No passwords at all** (replaces the old 10-char rule; remove password fields). **Treasurer and chair also need an authenticator-app second factor** (they move money / see everything).
- **Council grant:** ≥ 60% of members in the borough, checked quarterly from postcode districts. **Open:** do juniors count?
- **Walkround:** 20-minute tour before the card is switched on, no exceptions. Guide sees waiting joiners and ticks them off, activating the card. After three days untoured, one nudge email with the next two tour dates (stored in app).
- **Lapsed accounts are deactivated, never deleted.** Returning member pays and the old account wakes; match on payment to avoid duplicates. **Newsletter unsubscribes survive lapse and rejoin.**
- **Leaving: profile button**; runs to end of paid month, then card stops. No notice period.
- **Lost card:** reported from profile, dies instantly; £5 replacement at desk. A lost card tried at the door alerts the keyholder on shift (I must check what the controller sends on refusal).
- **Inactivity:** cards unused six months switch off (keyholders exempt); desk can re-enable.
- **125 kHz tags were a cost decision.** Don't re-argue.
- **A bounced email freezes new bookings** (I must check how the mail provider reports bounces).

## Privacy and data
- **Privacy notice promises no trail of comings and goings beyond 90 days** — a promise, not a setting. **One nightly job wipes raw door taps, refused-tap records and the desk pass log at 60 days**, so the oldest 30-day backup stays inside 90. No side archive.
- **Open, raise:** six-month inactivity and 12-month ticket clock need older last-used dates. Is one last-used date per card/ticket acceptable?
- Web logs rotate after 14 days. **No analytics**; strip the template's script.
- **Subject access requests:** chair handles by hand within 30 days; **password-protected zip, password in a separate email**. Write an admin-docs how-to, not an export button.

## Juniors (insurer, safeguarding)
- **Under 16:** inside only with own parent/guardian, within arm's reach while on any machine; trainers can end the session if the parent wanders.
- **Under 18:** never on table saw or lathe. Junior tickets cover only hand tools, soldering, 3D printers, sewing — no spinning blades, no resin. **Junior ticket lapses at 18, nothing replaces it**; they do the adult induction.
- Juniors can't hold bookings; the parent books and the session won't start unless the parent is tapped in. Junior profiles hang off the parent's account: no login, contact details, card or photo; hold name, DOB, relationship (parent, legal guardian, other relative). Everything goes to the account holder.
- **Nothing identifying a junior shown beyond staff and the parent**; shared views say "Junior". I owe a sweep.
- **Saturday junior club (11–15):** max 8 kids, at least two youth/club leads regardless; show place and lead counts. Club lead stands in for parent (insurer agreed in writing). **Parents sign kids in and out at the desk in person.**
- **Youth lead flag is computed:** on only with an in-date DBS date, no grace.
- **Safeguarding lead** sees junior profiles and parents; notified of junior incidents.
- **Open:** does "other relative" count as parent or need DBS? Are desk volunteers "staff" for junior names?

## Training and tickets
- **Tickets per machine**: trainee (legal name), trainer, machine, date. Searchable. **Kept 6 years.**
- **A year away from a machine means a re-check.** Clock restarts only when the machine reader sees the card during their slot. Email 30 days before lapse.
- **Trainers:** held that ticket ≥ 1 year and approved per machine by the safety officer. **No induction given in 18 months → dropped** until the safety officer reinstates.
- **Inductions:** booked like classes, free, one-to-one or one-to-two. **Trainer signs off in-app there and then, or refuses with a required one-line reason**; member may rebook after a week.
- **Annual insurer CSV:** safety officer exports all tickets with trainer and date, including leavers.

## Booking
- Default slot 1 hour, set per machine by techs. 3D printers booked by the print, up to 24 h; booker must be in to start.
- Book up to 14 days ahead (opens midnight), max 3 future bookings.
- Cancel up to start, no penalty; **slot returns to the calendar immediately, no hidden hold.**
- **No-show:** no reader tap within 15 min releases and logs the slot; three in a month → one-week booking ban.
- **Emails:** confirmation with .ics; no cancellation email unless someone else cancelled for you; **one reminder 24 h before, with only machine, time and ticket needed.**
- **Calendar shows "Display-first-name L."**, juniors as "Junior".
- Enforce all rules: pools, hot work, quiet power, noise, juniors, tickets, verification, bounce freeze, no-show ban, guests, laser balance.

## Classes
- **Each class has host, date, room, seats**; host chooses members-only or public (public listed without login).
- **Rooms: classroom, textiles corner, yard**; no overlaps; **yard April–September only.**
- Seats paid when reserved; cancel 48+ h ahead for refund to the card used, later none; never ask for bank details.
- Under four booked a week before → host may pull it, everyone emailed (**Open:** presumably full refund).
- **Public attendees** each need name and emergency contact before the day; **host gets the list the evening before.**
- **Hosts message attendees through the app, never see emails; replies route via the committee mailbox.** Hosts see only their own takings. After class, host enters attended count (number only) to judge repeats.

## Money
- **No cash.** Cards via the processor's hosted page; store references only. Never take money without the person pressing a button then; never charge saved details.
- **Desk card reader** logged in as the space; **daily total emailed to treasurer at closing, must match app sales.**
- **Exactly three plans:** **Standard £30/month** (AGM promise); **Hardship £15**, identical rights; **Family £45**: two named adults at one address, each with own email and card, plus under-18s without cards.
- **Hardship stays between member and treasurer.** Nothing may hint at it. **Private form to treasurer alone** — no vote, no list. **Approval email subject doesn't name the rate.**
- **Subs due the 1st for everyone; first month prorated by day.** Standing order (quoting member number) or monthly pay button; treasurer matches the bank statement Mondays. Nothing by the 10th: one polite email; 20th: card stops.
- **Lockers:** 20, monthly, first come first served; £3 as its own line, included in standing-order amount. Codes encrypted, visible only to renter and techs behind a reveal button.
- **Store:** cost + 10%; filament by the gram; balance can't go negative; top-up buttons £10 / £20. **Items under 50p sold in bags of ten.** **Free (price zero, marked free): PVA, sandpaper, masking tape, scroll-saw blades**; everything else priced.
- **Referrals:** £5 store balance each; credits list to treasurer on the 1st.
- **Stock count** first Sunday monthly; variances over £20 to treasurer.
- **Tool deposit:** £40 card hold (**Open:** unreturned tools).
- **No self-approval, ever** (2022 audit) — at every approval step, ticket sign-offs included.
- **Refunds** need a second approver who is neither refundee nor raiser. **Under £10 the desk can do it alone unless it's their own.** Top-up refund rules deferred.
- **Damage/loss bills are invoices with a pay link**, never deducted from balances or deposits. **Disputes: treasurer compares before/after photos side by side; without both, bill dropped.**

## Tool library
- ~40 tools, each with barcode and value = **second-hand replacement cost**. New tools donated or from the small-tools budget; **tech checks before a barcode is issued.**
- Hand tools home up to 7 days; power tools stay in. Checkout/return at desk only by a desk volunteer (hide scan buttons from others). **One open loan per member, up to three tools**; overdue blocks a new loan. Desk photographs each tool out and back.

## Safety incidents
- Log within 24 h: who, machine, what happened, what we changed (required). Sample data in dev/test only.
- Near misses may be anonymous; **anonymous near miss reaches the safety officer same day** and counts monthly.
- **Machine involved → tech told at once and decides out of order** (switch on that screen).
- Safety officer closes each with a note within 14 days. Committee dashboard shows a count only. **Open:** "what we changed" at logging or closing?
- Photos show machine/area, never the injury. Injured person's name and medical detail: safety officer and chair only.
- **Kept seven years, then safety officer reviews and deletes. Junior incidents flagged and kept longer (solicitor; Open: how long?).** Paper accident book retired, never destroyed.

## Roles and visibility
- Roles: desk volunteer, guide, keyholder, rota lead, trainer, tech, treasurer, safety officer, chair, youth/club lead (computed), safeguarding lead, class host; people may hold several.
- **Chair alone changes roles**, each logged (who, when), log visible to whole committee.
- **Desk volunteers see** names, paid-up status, tickets, today's bookings, pronouns and photos at tap-in; not payment history, addresses or DOB.
- **Treasurer alone** sees payment history and bank matching; **chair sees totals only.**

## Email
- From hello@ our domain, replies to shared inbox. **Plain-text part always; no images but the logo** (read on phones in car parks).
- Booking emails can't be turned off. Urgent safety notices reach everyone (juniors via account holder).
- **Newsletter:** monthly, chair-composed, unsubscribe link, separate from booking mail; unsubscribes honoured instantly, never reset. **Open:** opt-out by default?

## Infrastructure
- **SQLite, one file, one small server.** Don't suggest Postgres.
- Nightly snapshot to an object-lock vault, 30-day retention. I write the job; owner enters credentials. Snapshots are not the ticket archive.

## Next steps
1. Build work promised since 2025-08-10: plain-text emails; maintenance log and monthly checks; magic-link login and 2FA; 60-day wipe (taps, refused taps, pass log); closing auto tap-out; tally display; display/legal names; photo requirement; one account per email; inductions; yard season; laser beam-safe tick and £2 check; store bags and freebies; invoices and disputes; keyholder 08:30 alert and exemption; trainer 18-month drop; leave button and proration; hardship form; role-change log; host messaging and attendance; public attendee lists; unclaimed prints; junior sign-in/out and age-18 lapse; refund threshold; card reader daily email; incident retention and notifications.
2. Backup job and credential hand-off.
3. Exit-reader hardware note.
4. Sweep shared views for junior identifiers and hardship hints.
5. Check controller refusal output and mail provider bounce reporting.
6. Log rotation; remove analytics.
7. **Ask the owner every Open item**, in order: kiln/furnace; last-used dates vs 90-day promise; doors 08:00 vs 09:00; 21:45 names list vs no-names tablet; junior incident retention; whether resin printers run overnight and on which socket row; whether a non-32 A heavy-load pool is needed; then the rest.