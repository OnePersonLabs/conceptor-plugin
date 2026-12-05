# Project summary: makerspace booking and membership app

This summary replaces the conversation from 2025-02-10 to 2025-04-12. The owner runs a volunteer-run makerspace in a rented unit. We are building a new booking and membership app. The owner's decisions below are firm unless marked open. Most come from outside constraints: the fire certificate, the insurer, the landlord, the alarm contract, the fire officer, the AGM promise and the treasurer. Keep the reasons, because they decide edge cases.

## Guiding style (from the owner)
- **Keep it boring.** Nothing clever, nothing the committee will ring the owner about. The owner prefers that the machine enforce rules rather than people arguing ("I'd rather argue with a computer than with Gareth").
- **Plain website plus email only.** No push notifications, no installable app, no service worker. Half the members have old phones; the owner's mum's cracked phone showed half a page. The site must work on old and small phones.
- **Hard limits are refused, not warned.** "Warnings get clicked past."

## Physical and legal constraints, and what follows from them

### Headcount: 30 max (fire certificate)
- At most **30 people inside at any moment**. This counts **everyone**: members, volunteers, visitors and kids.
- The **live tally from taps is the source of truth**. Everyone taps in and taps out. Nobody edits the count by hand; the desk clipboard is always wrong. The owner agreed: "I'd rather the machine be wrong than a person be argued with."
- When the tally reaches the limit, the **entry reader goes red** for whoever comes next.
- **Every non-cardholder** (visitor, guest, kid without a card) gets a **temporary pass logged on the front-desk tablet the moment they arrive**, so they appear in the tally. No pass, not inside.
- **Guests:** a member can bring **up to two guests** and must **register them in the app the day before**. The desk tablet then has the names ready and passes take seconds. The form is names only.
- **Second reader by the exit** for tapping out. Using one reader for both directions caused a scrum on busy nights. I owe the owner a note on what hardware this needs.
- Implication: volunteers count toward 30, so they must tap in too. Under-16s with a parent count as separate people.

### Closing time and alarm
- The alarm firm **auto-arms at 22:15**. This is fixed in the contract and can't change without renegotiating the whole contract. Each **false callout costs £90**. Committee members keep asking to move it; the answer is no.
- **Everyone out and tapped off by 22:00 sharp.** The app sends a **nag at 21:45**, polite in tone (the owner gets the complaints). No stragglers finishing one last cut.
- **Member card door hours: 08:00 to 22:00, seven days a week, all year.** There are no winter or summer timetables, so nobody has to check one. The hours also appear on the login page.
- Keyholder access outside these hours has not been discussed.

### Hot work
- **Safety officer's rule:** sparks smoulder, so someone watches for fire for 30 minutes after any hot work. **Nothing spark-making may finish later than one hour before lock-up.** Lock-up is 22:00, so the **latest finish is 21:00**.
- The calendar **does not offer** later slots for spark-making machines. It refuses them; it doesn't warn.

### Electrical supply (landlord)
- The unit's supply **can't feed two heavy loads at once**. The main breaker trips, usually from **the big welder plus anything else power-hungry**.
- The landlord said **one more trip and we pay for his electrician**. I don't touch the wiring.
- **Welding bay is shut Monday and Thursday from 18:00** ("quiet-power evenings"), shown greyed on the calendar. The welders moaned; the owner considers two nights fair.
- **Open:** the calendar should probably also stop the welder overlapping another heavy load (a heavy-power pool, cap 1). The owner hasn't explicitly decided this. Raise it before building the welding bay rules.

### Woodshop extractor (fire officer)
- The extractor pulls enough air for **only two ducts open at once**. A third stops clearing properly, which is a **dust explosion risk**. This is a hard physical limit.
- **Woodshop pool:** at most two machines running at once, never three. The calendar **refuses the third booking outright**.
- Pool members now: **bandsaw, table saw, planer, mitre saw**. Techs can add more. The rule for membership is that anything throwing sawdust goes in this pool.
- The reason for the cap is **extractor airflow and ducts**, not sawdust in general. I once said "the sawdust is the thing we care about"; the extractor capacity is the real reason.
- I once said "the tech can still see which slots were turned away". The owner never asked for that, so it isn't a requirement.

### Equipment categories
- When a tech adds equipment in admin, it gets **one field, "category"**. Category decides both **which calendar row** the machine shows in and **which pool** its bookings count against. It is one field so nobody forgets to set the second.
- **Open:** one category means one pool per machine. If a machine is both dusty and a heavy electrical load, or the welder needs a power pool, a single category may not be enough. Raise this with the owner rather than quietly adding a second field.

### Laser
- **Nothing containing chlorine ever goes under the beam:** PVC, vinyl, some faux leathers. Burnt, it gives off acid gas. It ruined the last lens (£400) and is a lung hazard.
- Show this **prominently on the laser booking page**.

## Joining, accounts, identity
- **20-minute walkround with a volunteer** before a card is switched on. **No exceptions**, even for people who say they know workshops. Signup alone doesn't activate the card.
- **Date of birth is required at joining.** It is the only way the system knows who is a junior; volunteers must not guess ages. There is a short line next to the field explaining why we ask. Don't cut this field.
- **Emergency contact name and number are required** on every account, after last year's fainting incident when nobody knew who to ring. Keep the number format forgiving.
- **Login is email plus password, minimum 10 characters.** No magic links, no social sign-in, nothing fancy.
- **Lapsed membership means the account is deactivated, never deleted.** Tickets hang off the account. I removed the grace-period deletion.
- **Lost card:** the member reports it in the app (button on their profile). The **old card dies instantly**. The **replacement costs £5 at the desk**, paid by card, since there's no cash. Blanks cost us about £2.
- **Door tags:** stick with the **cheap 125 kHz proximity tags** from the old door; there are about 400 blanks. The reader just reports which tag it is. Don't assume anything fancier. These tags are easy to clone, but the owner decided on cost grounds. Mention it only if it becomes relevant; don't re-argue it.

## Juniors (insurer conditions, not negotiable)
- **Under 16:** only inside with **their own parent or guardian right alongside them**.
- **Under 18:** **never runs the table saw or the lathe**. The 16 line is about presence; the 18 line is about specific machines. Keep them separate.
- **A junior can't hold a machine booking.** The **parent books it**, and the app **won't start the session unless that parent is tapped in**.
- The age source is the DOB taken at joining.

## Training and competence (insurer)
- Every machine sign-off is a **"ticket"**, and that word is used on screen too. Each ticket stores **who was trained, who trained them, which machine, and the date**. A tick against a name is not enough; the paper sheets vanished twice.
- Tickets must be **findable by member name** for insurer queries.
- **Keep training records for 6 years after the fact**, in case a claim turns up late. They outlive almost everything else. **No cleanup or retention logic may touch them.**
- **Current competence:** anyone **away from a machine for a year** is **re-checked by a trainer** before using it again, however experienced they claim to be.

## Booking
- **Machines are booked in slots in the app.** The paper sheet is gone; it got double-booked and caused handwriting arguments.
- **Default slot length is 1 hour.** Techs set it **per machine** (3D printers need much longer). There is a length field on each machine record.
- Book **up to 14 days ahead** and hold **at most 3 future bookings**, after someone booked the laser every evening for three weeks.
- Pools, the hot-work cutoff, welding quiet-power evenings, junior rules and ticket/competence requirements all apply to bookings.
- **Machine status:** only **techs** can mark a machine out of order or back in service. **Desk volunteers get a "report fault" button** but can't change status.

## Classes and events
- Listed in the app as **structured entries: host, date, seat count**. Hosts are volunteers and **nobody is paid** for running one.
- **Seats are paid when reserved**, never on the day, because of no-shows (ten said yes, four came).

## Money
- **No cash anywhere**: desk, events, everything. Card or online only. The treasurer won't reconcile a tin again after it came up £11 short.
- **Card payments go through the processor's hosted page.** We **never see or store card numbers**, only the processor's reference. There is no card form on our side.
- **Subscriptions are paid by standing order.** Each member sets it up from their own bank, quoting their **member number**. The **treasurer matches them off the statement on Mondays**. **The app does not confirm subscription payments.** This avoids processor fees on most of our income.
- **Plans (exactly three, no student tier):**
  - **Standard: £30/month**, same as the old paper scheme. **Not raised this year; this was promised at the AGM.** It is not a nudgeable setting.
  - **Hardship: half price (£15)** with **exactly the same rights** as standard.
  - **Family: £45**, covering **two adults plus their own kids**.
- **Store cupboard:** sheet material, filament and resin are sold at **cost + 10%**. The 10% covers offcuts and losses. Show the shelf price already calculated.
- **Members top up an in-app balance by card**, and store purchases come off the balance. This avoids card fees on tiny purchases. Refund rules are deferred.

## Tool library
- **Hand tools** can be borrowed **to take home for up to 7 days**.
- **Power tools stay in the building** for now. The loan list shows hand tools only.

## Safety incidents
- **Every incident, accident or near miss** is logged in the app **within 24 hours**. The log records **who, which machine, what happened, and what we changed**. The form I described only listed the first three, so **make sure "what we changed" is included**.
- The **paper accident book is retired**. The owner said retired, not destroyed. I wrongly suggested throwing it away; don't say that on the safety page. Existing entries may matter to the insurer.
- **Privacy:** the injured person's name and any medical detail are visible **only to the safety officer and the chair**. Everyone else, including keyholders on the night, sees a **blanked version** that still shows what happened.

## Roles
- **Desk volunteer, keyholder, trainer, tech, treasurer, safety officer, chair.** One person can hold several.
- **The committee is not a role in the app**; it's simply whoever was elected.

## Email and notifications
- **All system email comes from one address, hello@ our domain**, and replies go to the shared inbox. People used to reply to noreply and get upset. The sender changes on every template.
- Members can turn off each kind of message, **except urgent safety notices** (recalls, failing guards). These **reach everybody on the books regardless of settings**. Only that kind is unswitchable.

## Infrastructure
- **SQLite: one file beside the code on the single small rented server.** Nothing to patch or babysit; it has been fine for a club this size. Don't suggest Postgres again.
- **Backups:** a **nightly snapshot of the whole data file** goes to the **hosting provider's object-lock vault, 30-day retention**, set and forget. I write the nightly job and **hand the owner the place to put the vault credentials**; the owner enters them.
- The 30-day backup retention is separate from the 6-year ticket retention. The **live database** must keep tickets for 6+ years; backups are not the archive.

## Open items and next steps
1. Write the nightly backup job and hand the owner the credential setup.
2. Raise with the owner: should the calendar enforce "welder never alongside another heavy load", and how does that fit the one-category, one-pool model?
3. Tell the owner what hardware the exit reader needs.
4. Refund rules for the top-up balance are deferred.
5. Keyholder access outside 08:00–22:00 is undefined; ask before assuming.