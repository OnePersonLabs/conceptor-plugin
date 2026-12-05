# Project summary: makerspace booking and membership app

This summary replaces the conversation from 2025-02-10 to 2025-08-09. The owner runs a volunteer-run makerspace in a rented unit; we are building its booking and membership app. The decisions below are the owner's and are firm unless marked **Open**. Most come from outside constraints: the fire certificate, insurer, landlord, alarm contract, fire officer, safeguarding, council grant, neighbours, the AGM promise, the 2022 audit, the privacy notice and the treasurer. Keep the reasons, because they settle edge cases. Refer to people by role and use they/them.

## Guiding style
- **Keep it boring.** The machine enforces rules so people don't have to argue.
- **Plain website plus email only.** No push, installable app or service worker; it must work on old, cracked phones.
- **Hard limits are refused, not warned** ("warnings get clicked past").
- **Wherever a rule blocks something, show the reason in words**, not a tooltip (e.g. "two machines already running", not a greyed-out slot).
- When the owner answers my proposal with a rule, build their rule and drop my idea.

## Headcount: 30 max (fire certificate)
- At most **30 people inside at once**, counting everyone: members, volunteers, visitors, kids, class attendees. No classroom exemption.
- **The live tally from taps is the truth**; nobody edits it by hand. At the limit the entry reader goes red. A **second reader by the exit** handles tapping out; I owe a hardware note.
- **Every non-cardholder gets a desk-tablet pass on arrival**; no pass, not inside. Passes die at closing. **From 21:45 the tablet lists passes not tapped out** so the keyholder can find those people.
- **Guests:** up to two per member, registered the day before (names only). Free, but **can't touch any machine**, even with their host. Block guest bookings and machine taps.
- **Open:** how are card-less juniors counted? Do the Monday cleaners tap in?

## Hours, closing, alarm
- **The alarm auto-arms at 22:15** under contract; a false callout costs £90, so don't move it. **Everyone out and tapped off by 22:00**, polite nag at 21:45.
- **Card hours 08:00–22:00 every day, including bank holidays** (the busiest days). **The only closed day is the annual deep clean**, announced by the chair a month ahead; store it as one special closed date, no holiday calendar. Show hours on the login page.
- **Cleaning firm** comes Monday mornings, replacing the volunteer rota, so cleaning is off the rota screen. **One special fob** opens the door and unsets the alarm **Mondays 06:00–08:00 only**. My claim that the alarm firm sees a "normal unset" is unverified.
- **Keyholder opening checklist item 1:** clear print beds, bin failed prints, log any failure; the opener ticks it.
- **Open:** keyholder access outside 08:00–22:00.

## Power, hot work, noise
- **Hot work:** nothing spark-making may finish after 21:00 (30-minute fire watch). Don't offer later slots.
- **Landlord supply:** two heavy loads at once trips the main breaker; one more trip and we pay the landlord's electrician. I don't touch the wiring.
- **Quiet-power evenings: Monday and Thursday from 18:00.** The welding bay is shut and greyed out then. These are the **only times anything on a 32 A socket other than the welder may be on**, and it may run till morning. Show this on the equipment page.
- **Welding bay:** 90-minute slots from 09:00 (09:00, 10:30, 12:00, 13:30, 15:00, 16:30, 18:00, 19:30); needs the welding ticket; 18:00 and 19:30 blocked Mon/Thu.
- **Kiln:** 32 A socket by the back door. Ceramics group has a standing booking Mon/Thu 18:30. £12 per firing, split by shelf space.
- **Enamelling furnace (added 2025-08-07):** 32 A, quiet-power evenings only, booked via the **ceramics calendar** "for now". **It trips the board if the kiln is also on.**
  - **Open, raise urgently:** the kiln's standing booking takes every quiet-power evening, possibly all night, leaving the furnace no window. Kiln/furnace mutual exclusion is needed.
- **Bench sockets drop at 22:00 on a timer.** **The filament farm row is wired out of the timer** (note on equipment page). **3D prints may run overnight** in the steel cabinet; prints are exempt from closing, people are not.
- **Noise:** no planer, thicknesser or router after 20:00 (the flat upstairs complained). Calendar blocks them with the reason. **Open:** does this include the CNC router?
- **Neighbour complaints:** short desk-tablet form (when, what was running, who took it); the chair reads them monthly.

## Woodshop extractor (fire officer)
- **The extractor clears two ducts, so at most two pool machines run at once**; a third risks a dust explosion, so **the third booking is refused**.
- Pool: bandsaw, table saw, planer, mitre saw, **CNC router** (added 2025-07-09). Principle: anything throwing sawdust is in the pool. **Open:** thicknesser and handheld router.
- **Filters swapped every 200 hours** of woodshop use, summed from readers; **tech alerted at 180**; counter shown on the equipment page.

## Equipment
- Each machine has **one "category" field**, setting its calendar row and pool. **Open:** only one pool per machine; raise it rather than adding a field.
- Each machine reader keeps a **run-time counter**, shown on equipment admin.
- **Only techs mark machines out of order / back in service**; desk volunteers get "report fault". **Out of order drops all future bookings and emails those affected.**
- **QR sticker on every machine** linking to its page (manual, status, who to ask); techs print from admin; code generated from the page URL.
- **Laser:**
  - No chlorine (PVC, vinyl, some faux leathers); show prominently.
  - **Store sheet only; no bring-your-own.**
  - **Job form asks material and thickness from dropdowns** fed by stock records, no free text; logged against the booking to build a settings library.
  - **One-hour slots, at most two in a row per person per day** (most fought-over machine). **Open:** two per day total?
  - **Offcuts go in the free bin**, untracked.
- **Resin printers:** two, in the vented cabinet by the back door (its own location). Store resin only; separate resin ("vat") ticket required.
- **Hazardous waste** collected quarterly, £60; tech reminded two weeks before.

## Joining, accounts, identity
- **The join form holds only what runs the membership; no marketing/newsletter consent box.**
  - Required: name, email, DOB (with a line explaining why), emergency contact name and number, address (first line, town, postcode).
  - Optional: pronouns; "who sent you" (member number).
  - **Email verified before first booking.**
- **Pronouns:** optional free text, **shown only to desk volunteers and trainers** (2025-06-12).
- **DOB shown only to the member on their own profile.** No ages anywhere, no birthday emails, hidden on all admin screens and exports; used only to compute junior status. **Open:** may the safeguarding lead see a junior's DOB?
- **Council grant:** at least 60% of members must live in the borough, checked quarterly from postcode districts; the app computes it. **Open:** do juniors count?
- **Walkround:** 20-minute tour before the card is switched on, no exceptions. The **guide** sees waiting joiners and ticks them off, which activates the card. After three days without a tour, **one nudge email with the next two tour dates**, so tour dates live in the app.
- **Login:** email plus password, minimum 10 characters.
- **Lapsed accounts deactivated, never deleted.** **A returning member just pays and the old account wakes up** (same number and history, no join form). Match on payment to avoid duplicates like Mark's.
- **Lost card:** reported from the profile, dies instantly; £5 replacement paid at the desk.
- **Cards unused six months switch off**; the desk can re-enable.
- **125 kHz tags were a cost decision.** Don't re-argue.
- The door controller logs refused taps with a reason. **A lost card tried at the door alerts the keyholder on shift**, so the app must know who's on shift. I still need to check what the controller sends on refusal.
- **A bounced email freezes new bookings** until fixed. I still need to check how the mail provider reports bounces.

## Privacy and data (promises)
- **Privacy notice promises no trail of comings and goings beyond 90 days.** People joined on that wording: a promise, not a setting. Purge door and reader tap events at 90 days.
  - **Open, raise:** six-month card inactivity and the 12-month ticket clock need last-used dates older than 90 days. Is one last-used date per card/ticket acceptable?
- **Web logs kept 14 days then rotated. No analytics at all**; strip the template's analytics script.
- **Subject access requests:** the chair has 30 days and does them by hand (two ever). Write an admin-docs how-to, not an export button.

## Juniors (insurer and safeguarding; not negotiable)
- **Under 16:** inside only with their own parent/guardian. **While a junior is on any machine, the parent stays within arm's reach** (2025-07-21), and **trainers can end the session** if the parent wanders.
- **Under 18:** never on table saw or lathe. Junior tickets only: hand tools, soldering, 3D printers, sewing. No spinning blades, no resin.
- **A junior can't hold a booking.** The parent books from their own account; the session won't start unless that parent is tapped in.
- **Junior profiles hang off the parent's account**: no login, contact details or **card**. They hold name, DOB, relationship (parent, legal guardian, other relative). **Everything goes to the account holder; no direct line to a child.**
- **Nothing identifying a junior is visible beyond staff and the child's parent.** Shared views, including calendar slots, say "Junior". I owe a sweep.
- **Saturday junior club (ages 11–15):**
  - **Capped at 8 kids, at least two youth/club leads regardless.** Parents book places; show place and lead counts.
  - **The club lead stands in for the parent** (insurer agreed in writing).
  - **Youth lead flag is computed**: on only with an in-date DBS certificate date entered. Any adult in charge of someone else's child needs current DBS, no grace period.
- **Safeguarding lead role:** sees junior profiles and attached parents; notified of incidents involving a junior (blanked like everyone else).
- **Open:** does an "other relative" count as the parent or need DBS? Are desk volunteers "staff" for junior names?

## Training and tickets
- **Tickets are per machine, not per room.** Each stores trainee, trainer, machine, date; findable by name; **kept 6 years**.
- **A year away from a machine means a trainer re-check.** The clock restarts only when the machine reader sees the member's card during their slot. **30 days before lapse**, email: book and use it, or you'll need a re-check.
- **Trainers must have held that machine's ticket at least a year and be approved per machine by the safety officer** on their screen.
- **Annual insurer export:** safety officer exports one CSV of all tickets with trainer and date, **including people who have left**.

## Booking
- **Slot length:** default 1 hour, set per machine by techs (welding 90 min, laser 1 hour). **3D printers booked by the print, up to 24 hours; booker must be in the building to start** (check the tally).
- Book **up to 14 days ahead**, **max 3 future bookings**.
- **Cancel up to the start, no penalty.**
- **No-show:** no reader tap within 15 minutes of start releases and logs the slot (same reader event as the ticket clock). **Three in a month = one-week booking ban.**
- **Emails:** confirmation **immediately on save with .ics**; **no cancellation email unless someone else cancelled for you** (e.g. out of order); one reminder 24 hours before.
- **Calendar shows "First name L."** so people can ask to swap; junior slots say "Junior".
- Enforce all rules: pools, hot-work cutoff, quiet power, noise curfew, junior rules, tickets, email verification, bounce freeze, no-show ban, guest ban.

## Classes and events
- **Each class has host, date, room, seats.** Host sets seats and chooses **members-only or public**; public classes listed on the website without login.
- **Rooms: classroom, textiles corner, yard.** No same-room overlaps, checked on save.
- **Seats paid when reserved.** Cancel **48+ hours ahead: refund to the card used**; later, no refund. Never ask for bank details.
- **Under four booked a week before: host can pull the class** with a button; everyone booked emailed at once via normal booking mail. **Open:** presumably full refund; confirm.
- Hosts see only their own classes' takings.

## Money
- **No cash.** Cards via the processor's hosted page; store references only. **Never take money without the person pressing a button at that moment**; never charge saved details.
- **Desk card reader** for replacements and odds, **logged in as the space, not a person**.
- **Plans (exactly three):** **Standard £30/month** (AGM promise; not a setting); **Hardship £15**, identical rights; **Family £45**: two named adults at one address plus their kids under 18, a card per adult, none for kids.
- **Hardship stays between member and treasurer.** Nothing may reveal or hint at it: no plan column, amounts, badges or giveaway sorting.
- **Subs:** standing order (quoting member number) or monthly pay button. Treasurer matches the bank statement Mondays. **Nothing by the 10th: one polite email; on the 20th the card stops opening the door** until sorted. Hooks into the matching run.
- **Lockers:** 20, monthly, first come first served. **£3 shown as its own line** on the pay screen and included in the standing order amount members are told. Codes encrypted, visible only to renter and techs behind a reveal button.
- **Store:** cost + 10%, calculated price on the shelf; filament by the gram, priced to the penny; **balance can't go negative** (buy blocked, shortfall shown); **top-up is two big buttons, £10 or £20**, no typed amounts.
- **Referrals:** both members get £5 store balance; treasurer gets a credits list on the 1st.
- **Stock count:** first Sunday monthly, by whichever tech is in, on the count screen. **Variances over £20 go to the treasurer.**
- **Tool deposit:** £40 card hold, released on return. **Open:** unreturned tools.
- **No self-approval, ever** (2022 audit): nobody approves refunds, waivers or ticket sign-offs benefiting themselves. A general check at every approval step.
- Top-up refund rules deferred.

## Tool library
- About 40 tools. **Hand tools go home up to 7 days; power tools stay in.**
- **Checkout/return at the desk only, by a desk volunteer** (a mitre saw once walked); hide scan buttons from everyone else.
- **One open loan per member, up to three tools**; a fourth is refused. **An overdue loan blocks a new one**: desk sees a warning, checkout disabled.
- Desk photographs each tool out and back; photos on the loan record.

## Safety incidents
- Every incident, accident and near miss logged within 24 hours: who, machine, what happened, what we changed. **"What we changed" required** (feeds the insurer's renewal questionnaire). Sample data in dev/test only.
- **Near misses can be anonymous**: name optional; machine and what happened required.
- **Safety officer closes each with a note within 14 days.** Committee dashboard shows **only a count** of open incidents. **Open:** "what we changed" at logging or closing?
- **Photos may show machine or area, never the injury**; safety officer can delete violators.
- Injured person's name and medical detail visible only to safety officer and chair; others see a blanked version.
- **The paper accident book is retired, never destroyed.**

## Roles and visibility
- **Roles:** desk volunteer, guide, keyholder, trainer, tech, treasurer, safety officer, chair, youth/club lead (computed), safeguarding lead, class host. Several per person allowed. The committee is not a role.
- **Desk volunteers see** names, subs paid-up status, tickets, today's bookings, pronouns; **not** payment history, addresses, billing or DOB.
- **Treasurer alone** sees payment history and bank matching. **Chair sees totals only.**

## Email
- From hello@ our domain; replies to the shared inbox.
- **Booking emails can't be turned off.** Urgent safety notices reach everyone; for juniors, via the account holder.
- **One monthly newsletter** written by the chair on a compose screen, with unsubscribe link, separate from booking mail. Supersedes the older "switch off each kind of message". **Open:** opt-out by default, given no consent box?

## Infrastructure
- **SQLite, one file, one small rented server.** Don't suggest Postgres.
- **Nightly snapshot** to the provider's object-lock vault, 30-day retention. I write the job; the owner enters credentials. Backups are not the ticket archive.

## Next steps
1. Nightly backup job and credential hand-off.
2. Exit-reader hardware note.
3. Sweep shared views for junior identifiers and hardship hints.
4. Check the controller's refusal output and the mail provider's bounce reporting.
5. Implement 90-day tap purge and 14-day log rotation; remove analytics.
6. **Ask the owner** about every **Open** item, starting with the kiln/furnace conflict and last-used dates vs the 90-day promise. Also ask whether resin printers run overnight and which socket row they're on, and whether a non-32 A heavy-load pool is needed.