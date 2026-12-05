## D001 (2025-02-10)
agent: ok, empty notes file for the new booking app. Where do you want to start, how people join or how they book?
owner: joining. what happens before they can get in the building
agent: Right now I've got a signup form that creates an account and issues a card straight away. That feels too quick to me. What should stand between signup and a live card?
owner: right, starting the new booking app notes here. anyone joining has to do the 20 minute walkround with a volunteer before their card is switched on, no exceptions even for people who say they know workshops.
agent: Understood. The card stays off until a volunteer has done the walkround with them.

## D002 (2025-02-10)
agent: I'm sketching the door logic today. Is there any limit on how many people can be in the unit at once? The fire paperwork might say.
owner: hang on digging out the certificate. yes
owner: fire certificate for the unit says thirty bodies max inside at any one moment, and that counts volunteers, visitors and kids, not just members. so the system has to know the headcount.
agent: Got it. So the system has to count everyone physically in the unit, not just cardholders. That changes what the entry reader needs to know.
owner: yeah thats why im telling you now

## D003 (2025-02-11)
owner: just been on the phone with the alarm firm again, third time this month
agent: Is something wrong with the alarm?
owner: no, someone in the committee thinks we could just have them move the time later so people can stay longer. told them
owner: alarm firm arms the unit automatically at 22:15 and every false callout costs us ninety quid. the arming time is in the contract, cant be changed without renegotiating the whole thing.
agent: Okay. I'll treat that time as a fixed fact when I build anything around closing.

## D004 (2025-02-15)
agent: Before I model junior members: do you want age rules written into the system, or left to the desk to judge case by case?
owner: was going to say desk judges, then i remembered the insurer call. it's written into the policy anyway
owner: under 16s only come in with their own parent or guardian right alongside them, and nobody under 18 runs the table saw or the lathe. insurer made that a condition so its not up for debate.
agent: That gives two age lines, sixteen and eighteen, and the second one is about specific machines. I'll keep them separate.

## D005 (2025-02-17)
owner: paper sheet on the wall got crossed out again, two people both said they had the bandsaw at six
agent: That's the third time you've mentioned it. Want the app to take over booking?
owner: yes please, id rather argue with a computer than with gareth
agent: Fair. Do you want me to sort out the calendar view first, or the rules around it?
owner: machines are booked in slots through the app, no more paper sheet on the wall. the paper kept getting double booked and then people argued about whose handwriting was first.

## D006 (2025-02-17)
agent: Training records: should I keep them as long as the membership, or longer? I can default to a year or two if there's no rule.
owner: hm. i think the insurer said something about claims turning up late. one sec, rang them last week
owner: insurer wants proof of who was trained on what, by whom, for six years after the fact, in case a claim turns up late. so those records have to outlive pretty much everything else we hold.
agent: That's long. I'll make sure nothing in the cleanup logic can touch them.

## D007 (2025-02-19)
owner: fire officer came round this morning, he was in the woodshop for ages poking at the extractor
agent: Any problems? I can look at what the woodshop calendar does if he flagged something.
owner: nothing failed, but he flagged one thing, the air it pulls
owner: the extractor only pulls enough air for two ducts open at once. open a third and it stops clearing properly, which the fire officer flagged as a dust explosion risk. hard physical limit.
agent: Understood. I'll keep that in mind when I get to the woodshop calendar.

## D008 (2025-02-22)
agent: Pricing page next. Is there a placeholder for the standard monthly fee, or do you want to think about it?
owner: i was thinking bump it a few quid, electric bill is awful. then i remembered what i said in the hall
owner: standard membership is thirty pounds a month, same as the old paper scheme. not raising it this year, we promised at the agm.
agent: Okay, I'll put the current figure in and not make it a variable people can nudge.

## D009 (2025-02-23)
agent: The alarm arms at 22:15. When do you want people out by, and when should the app warn them? I'd guess leave a gap before the alarm so nobody gets caught.
owner: if we say quarter past someone's always mid cut. so
owner: everybody has to be out and tapped off by ten pm sharp, and the app sends a nag at quarter to. no stragglers finishing one last cut, the alarm doesnt care.
agent: Ok. I'll write the nag for quarter to ten and keep the tone polite, since you'll get the complaints.

## D010 (2025-02-24)
agent: For login, do you want magic links, social sign-in or plain passwords? Magic links would cut support calls, I think, but they need working email every time.
owner: whatever the committee are least likely to ring me about. nothing clever
owner: login is email plus a password, minimum ten characters. keep it boring, i dont want to support anything fancy right now.
agent: Fine, I'll keep the sign-up screen short and skip anything extra.

## D011 (2025-02-24)
owner: join form is getting long lol
agent: I can trim fields. Which would you drop first? I'd cut date of birth, it's personal and not everyone will want to give it.
owner: no wait. think about the door, how do volunteers know who's a junior
owner: we ask for date of birth when someone joins. thats the only way the system knows who counts as a junior, i dont want volunteers guessing ages at the door.
agent: Right, that's the only source. I'll put a short line next to it saying why we ask.

## D012 (2025-02-26)
agent: Store cupboard sales: flat price list or a markup on cost? A flat list means someone updating it every time the supplier's prices shift.
owner: markup. we lose a lot of offcuts and stuff just walks off
owner: sheet material, filament and resin get sold from the store cupboard at cost plus ten percent. the ten percent covers offcuts and the stuff that goes missing.
agent: Okay, so the price is worked out from what you paid. I'll show the shelf price already added up.

## D013 (2025-02-27)
agent: When the desk and the door reader disagree about who's inside, which one wins? I need to know what to trust.
owner: desk keeps a clipboard as well, it's always wrong
owner: the live tally of who is inside is the source of truth. everyone taps in and taps out, and when the tally hits the limit the entry reader goes red for whoever comes next.
agent: So no manual edits to the count, only taps. And the reader goes red at the limit, got it.
owner: yep, i'd rather the machine be wrong than a person be argued with

## D014 (2025-02-28)
owner: can you do a page for classes? people keep asking me what's on and i get it wrong
agent: Sure. Do you want each listing to be free-form text, or structured so I can sort and filter later?
owner: structured, the noticeboard has turned into a mess. here's what each one needs
owner: workshops and classes are listed in the app with a host, a date and a seat count. hosts are volunteers, nobody gets paid for running one.
agent: Got it, I'll build a plain list first and see how it looks.

## D015 (2025-03-02)
agent: Sign-offs on machines: should I just store a tick against the member's name?
owner: no, the paper sheets vanished twice and then we couldn't prove anything. needs more than a tick
owner: every machine sign-off is stored with who trained them, which machine and the date. we call it a ticket. the paper sheets used to vanish and that wont do for a claim.
agent: Ok. 'Ticket' it is, I'll use that word on screen too.
owner: yeah, they have to be findable by name when the insurer ask

## D016 (2025-03-02)
agent: Calendar question. If two woodshop machines are already booked in an hour, should a third booking go through with a warning?
owner: warn and let them carry on? no wait. warnings get clicked past
owner: woodshop pool allows two machines running at once, never three. the calendar has to refuse the third outright, not just warn.
agent: Understood, so the booking just fails with a message. Good, and the tech can still see which slots were turned away.

## D017 (2025-03-03)
owner: someone replied to a reminder yesterday and it bounced, they were quite cross
agent: Those go out from a no-reply sender right now. I could add a reply-to header, or change the address entirely.
owner: just change it, i dont want to explain headers to the committee
owner: all system emails come from one address, hello at our domain, and replies land in the shared inbox. people were replying to noreply and getting upset.
agent: Easy. I'll change the sender on every template in one go.

## D018 (2025-03-05)
agent: What hours should member cards work on the door? I can set winter and summer timetables if you want, it's a small change.
owner: i was thinking different in winter, but then nobody knows when they can come. i get the emails about that
owner: member cards open the door from eight in the morning until ten at night, seven days a week. same hours all year so nobody has to check a timetable.
agent: Fine, one rule all year. I'll put the hours on the login page too.

## D019 (2025-03-06)
agent: I've drafted the roles dropdown for the admin page. Anything missing? The committee is on there as well, right?
owner: committee is whoever got elected, not a thing in the app. roles are desk volunteer, keyholder, trainer, tech, treasurer, safety officer, chair
owner: roles so far: desk volunteer, keyholder, trainer, tech, treasurer, safety officer, chair. one person can hold several. committee is whoever was elected, not a role in the app.
agent: Understood. So one person can have three of those without trouble.

## D020 (2025-03-07)
owner: found the accident book in the drawer, last entry is from october. nobody uses it, i checked
agent: So incidents are going missing. Should the app take that over, or keep both?
owner: every incident, accident or near miss, gets logged in the app within 24 hours: who, which machine, what happened, what we changed. the accident book in the drawer is retired.
agent: And the paper book gets thrown away? I'll mention it on the safety page. Ok. The form will ask who, which machine and what happened.

## D021 (2025-03-07)
owner: morning. booking screen looks nice btw, my daughter tried it
agent: Good. One thing I need from you: how long should a booking slot be by default? I've got fifteen minutes as a placeholder.
owner: an hour for most things. the printers are different, someone prints for six hours
owner: default slot length is one hour and techs can set it per machine. most people want an hour, the 3d printers obviously need longer.
agent: Right, I'll put a length field on each machine record.

## D022 (2025-03-10)
owner: the calendar's looking busy on saturdays, people are tripping over each other in the woodshop
agent: I'd like to group the dusty machines under a name so the calendar can count them together. Do you have one?
owner: anything that throws sawdust sits in the one pool we named woodshop, so the calendar can tally across the lot. bandsaw, table saw, planer and mitre saw for now.
agent: Okay, those four for now, and the tech can add more later. Handy to have them in one place anyway, since the sawdust is the thing we care about.

## D023 (2025-03-11)
owner: the security folks at the meetup scared me about card numbers, i dont want them anywhere near our server
agent: Then we send people to the payment processor's own page to pay and keep only their reference?
owner: payments go through the card processor's hosted page. we never see or store card numbers ourselves, only the processor's reference. less to leak.
agent: Good. Less to lose, less to patch. I'll get on with it. I'll use their hosted page for the checkout, no card form on our side at all.

## D024 (2025-03-11)
agent: What about visitors without a card? If they just walk in with a member they dodge the tally, and the door reader can't see them.
owner: thats the whole problem with the headcount. can't have it
owner: every non-cardholder gets a temporary pass logged on the front desk tablet the moment they arrive, so they appear in the live tally same as a cardholder. no pass, not inside.
agent: A tablet at the desk then, simple enough. I'll make the pass form quick. Anyone arriving without a card gets logged the moment they come in.

## D025 (2025-03-11)
agent: For store purchases, do you want people to pay by card on each one? That's easy to build.
owner: ugh 80p for screws with a card fee, no. thinking of something else
owner: members top up a balance in the app by card and store purchases come off that balance. saves fiddling with tiny payments for a bag of screws.
agent: A balance screen, then. I'll leave refund rules for another day. People can top up whenever, and I'll keep the shop screen quick to use.

## D026 (2025-03-13)
agent: On the incident log, who sees names and medical details? Keyholders, so they can follow up?
owner: i was going to say all keyholders. but thats too many people knowing about someone's injury
owner: what happened to someone's body is nobody else's business. the injured person's name and any medical detail are seen only by the safety officer and the chair, everybody else gets a blanked version.
agent: Understood. A blank version for the others, so they still see the shape of what happened.
owner: yep. chair and safety officer, nobody else, even keyholders on the night

## D027 (2025-03-18)
owner: landlord emailed again about the breaker, he's not happy. says he'll send us his bill
agent: Is it one particular machine that trips it?
owner: the big welder, usually with something else hungry on. so
owner: the unit's supply cant feed two heavy loads at the same moment, the main breaker trips. landlord said one more trip and we pay for his electrician. the big welder plus anything else hungry is the usual culprit.
agent: Understood. That will shape how I do the welding bay in the calendar. Not touching the wiring myself, just keeping it in mind.

## D028 (2025-03-21)
owner: had a go at the app on my mum's phone, it's a cracked old thing and half the page didnt show
agent: Do you want push notifications for reminders? A bit of extra work with the service worker, but doable.
owner: no push notifications and no app to install. its a website and it sends email. half our members have ancient phones.
agent: Okay, email only, plain site. That simplifies a lot.
owner: yes. plain website and emails, that's all anyone can cope with

## D029 (2025-03-22)
owner: someone took a year out and came back, i thought their account would be gone and i panicked
agent: Right now I've got accounts deleted after a grace period. Do you want to keep that, with a longer wait?
owner: no, no deleting. i just remembered the tickets
owner: when a membership lapses we deactivate the account, we dont delete it. the tickets hang off the account and i am not losing those because someone took a year out.
agent: Ok, deactivated and kept. I'll take the grace period out.

## D030 (2025-03-23)
agent: Booking rules next, I think. How far ahead should people be able to book, and is there a cap on how many bookings they can hold at a time?
owner: somebody had the laser booked every evening for three weeks last month lol
owner: you can book up to 14 days ahead and hold at most three future bookings. stops one keen person hoovering up the laser for the whole month.
agent: Fourteen days out and three at a time, okay.

## D031 (2025-03-23)
owner: two cards lost this week, i keep sorting it out by hand
agent: Want a self-service route in the app instead of you doing it?
owner: yes. and the old one needs to stop working the second they say, otherwise whoever finds it walks in. blanks are cheap but not free
owner: lost card: member reports it in the app, old card dies instantly, replacement costs five pounds from the desk. we buy the blanks at about two so thats fine.
agent: Understood, I'll put the button on their profile.

## D032 (2025-03-24)
owner: just had the third no-show email from a host this month, ten said yes and four turned up
agent: That's about paying for classes, I assume? Right now it's pay on the day.
owner: event tickets are paid when you reserve the seat, no pay on the day. hosts got sick of ten yeses and four people showing.
agent: Fine, I'll move payment to the reserving step. That should make the numbers on the host's page more honest too.

## D033 (2025-03-26)
owner: had a go at adding the new planer, took me ages to find where it goes
agent: When a tech adds a machine in admin, how does the calendar know which row it goes in, and which counts it against?
owner: should be one field that does both. otherwise someone forgets
owner: each bit of equipment gets a category when a tech adds it in admin. category decides which calendar row it shows in and also which pool its bookings count against.
agent: Okay, one field, and I'll call it category.

## D034 (2025-03-26)
owner: found some vinyl under the laser, someone was about to cut it, shouted at them in time
agent: Should the system enforce something about materials?
owner: the last lens it ruined was 400 quid. not that. the fumes, the acid gas
owner: nothing with chlorine in it ever goes under the beam. pvc, vinyl, some faux leathers. burnt, it gives off acid gas, it ate the last lens and its a lung hazard for whoever is standing there.
agent: Ok. I'll make that visible on the laser booking page too.

## D035 (2025-03-27)
owner: had a kid faint last year and we had to ring half the building before we found who to call
agent: On the sign-up form, is the emergency contact optional?
owner: i'd have said so, but the fainting thing last year
owner: emergency contact name and number is required on every account. had a fainting incident last year and nobody knew who to ring.
agent: So required, no skipping the field. I'll make the number format forgiving.

## D036 (2025-03-30)
agent: Can a member bring guests? How many, and how do they check in? A guest with no card is a headcount problem.
owner: two feels right but the desk needs warning or the queue goes out of the door
owner: a member can bring up to two guests but has to register them in the app the day before, so the desk tablet has the names ready and the passes take seconds.
agent: A form on the member's page then. I'll keep it to names only.

## D037 (2025-03-30)
agent: Tool library: how long can people keep things at home? I'm assuming it covers everything on the shelves, power tools too.
owner: i keep going back and forth on the drills and the sander. someone will drop one in the bath
owner: hand tools can be borrowed to take home from the tool library for up to seven days. power tools stay in the building for now, too much to go wrong.
agent: Got it, the loan list only shows the hand tools then.

## D038 (2025-03-30)
owner: a mum asked if her 14 year old can just book the laser himself, she was very keen
agent: What do you want juniors to be able to do in the app? Right now a junior profile could book like anyone.
owner: i dont love it. insurer would hate a kid alone in the system. thinking
owner: a junior cant hold a machine booking on their own. the parent books it, and the app wont start the session unless that parent is tapped in too.
agent: So the parent's tap is a gate on starting. I'll build it that way.

## D039 (2025-03-31)
agent: Desk volunteers keep marking machines as broken and then the techs have to fix the record afterwards. Who should be able to change status?
owner: i like that they report things. just not decide things
owner: only techs can mark a machine out of order or back in service. desk volunteers can report a fault but not change the status.
agent: Okay, desk gets a report-fault button.
owner: keeps it clean, otherwise it gets awkward with the volunteers

## D040 (2025-03-31)
owner: treasurer is threatening to quit over the cash tin again, last count was 11 quid out
agent: Is that a cue to stop taking cash at the desk? I can leave a cash option on the till screen otherwise.
owner: no, i mean everywhere. events, the lot
owner: no cash at all. card or online only, the treasurer wont reconcile a tin again after last time. applies to the desk, events, everything.
agent: I'll take cash off every payment screen, then.

## D041 (2025-04-01)
agent: A member who hasn't touched a machine for a long time: do I ask for a re-check after two years? Or leave it to the trainer's judgement?
owner: insurer's phrase is 'current competence', two years is too loose. so
owner: insurer's wording is 'current competence'. anyone who has been away from a machine for a year gets re-checked by a trainer before touching it again, however experienced they say they are.
agent: And experience doesn't waive it. Got it.
owner: yes, even the people who say they used to run a workshop

## D042 (2025-04-01)
agent: Door reader hardware: do you want to price new readers and fobs? I can find a few options.
owner: hold on. we have a box of the old tags, probably four hundred
owner: sticking with the cheap 125khz proximity tags the old door used, we have four hundred blanks in a box. the reader just needs to tell us which tag it is.
agent: Okay, I'll write the reader code to work with those and not assume anything fancier.
owner: cheaper than anything and saves a trip to the shop

## D043 (2025-04-01)
agent: Time to pick a database. I was going to suggest Postgres. It's what people usually do, and it scales if the club grows.
owner: who's going to patch it? nobody. we rent one small server and it has been fine
owner: sqlite. one file sitting beside the code on the one small server we rent. nothing extra to babysit or patch, and it has been fine for a club our size.
agent: Fine, then a file next to the code. No server to run, nothing to patch, and the backups are just a file copy.

## D044 (2025-04-02)
agent: How many membership plans does the billing page need? I've sketched standard, student and family so far.
owner: student got asked about. but i dont want a pile of tiers to explain. standard, one for people struggling, and family
owner: three plans: standard, hardship at half price with exactly the same rights, and family which is two adults plus their own kids for forty five. keep it to three, no student tier.
agent: Okay, three. And the cheap one gets the same rights as the standard one?
owner: yes obviously, same rights

## D045 (2025-04-06)
agent: I've built email preferences so people can turn each kind of message off. Does that cover everything the system sends?
owner: no wait. what about a recall notice, a guard that's failing. if someone's turned everything off they'd miss it
owner: urgent safety notices, like a recall or a guard failing, reach everybody on the books whatever their notification settings say. thats the one message nobody gets to opt out of.
agent: Right, I'll mark that kind as unswitchable.
owner: only for that kind of notice though, the rest is up to them

## D046 (2025-04-06)
owner: saturday was a mess at the door, half the queue was people tapping out and the rest tapping in
agent: Right now the same reader handles both directions. I could add a faster tap or a bigger gap between taps.
owner: no. different idea
owner: a second reader goes by the exit for tapping out. using the entry one for both directions caused a scrum at the door on busy nights.
agent: A second reader by the exit then. I'll tell you what hardware that needs.

## D047 (2025-04-10)
agent: Hot work finishing at 21:45 would be close to lock-up. Do you want a rule against that, or just a warning to the booker?
owner: safety officer would explode. she watches for fire after sparks, half an hour at least
owner: sparks smoulder. after any hot work someone stays thirty minutes watching for fire, so nothing spark-making may finish later than an hour before we lock up. safety officer's rule.
agent: Okay, so the calendar simply won't offer those late slots for spark-making machines.

## D048 (2025-04-10)
agent: Back to subscriptions. I assumed each month's fee goes through the card processor. Is that right?
owner: fees on the bulk of our income, no way. treasurer would cry
owner: subs by standing order: each person sets it up from their own bank quoting their member number, and the treasurer matches them off the statement on mondays. no processor fees on the bulk of our income.
agent: Fair. Does the app need to confirm each payment arrived?
owner: treasurer will check her statement, leave it thanks, that's one worry less

## D049 (2025-04-11)
owner: welders were at me again about wanting the bay open every night
agent: The breaker issue is why it's limited, right? What schedule do you want in the calendar?
owner: i know they hate it but the landlord. look,
owner: welding bay is shut monday and thursday from six, we're calling those quiet-power evenings. the welders moaned but two nights is fair.
agent: Right, two evenings a week. I'll make them show up on the calendar greyed.

## D050 (2025-04-12)
agent: Backups. Do you want me to script something to copy the data file elsewhere, or just rely on the server provider?
owner: i want to never think about it again. offsite, something that can't be deleted by accident
owner: nightly snapshot of the whole data file goes to the hosting provider's object-lock vault with thirty day retention. set and forget.
agent: Okay. I'll write the nightly job and hand you the vault credentials to put in.

## D051 (2025-04-12)
agent: The join form is nearly done. Should I add a tick box for newsletters and marketing emails? Most sign-up forms have one.
owner: no. i was going to, then thought about the complaints we got last time we emailed people stuff they didnt ask for
owner: we deliberately never asked for marketing consent when people join. the form only covers what we need to run the membership. shorter form, fewer complaints.
agent: Okay, nothing on the form except what runs the membership.

## D052 (2025-04-13)
agent: For juniors, I've given each one a login so they can see their own bookings. Is that okay?
owner: safeguarding lead said something about this on tuesday. let me check my notes
owner: junior profiles hang off a parent's account and carry no login and no contact details of their own. safeguarding lead wants zero direct line from us to a child.
agent: Understood. I'll take the login out and hang the profile off the parent. Ok. Contact details go with the parent.

## D053 (2025-04-13)
owner: half the people who join never get shown round, they pay and vanish. annoying
agent: Could the system chase them? I'd need to know when it's worth starting.
owner: give them a few days to sort themselves out first
owner: new joiners who still havent been shown round after three days get a nudge email with the next two tour dates. otherwise they pay and drift off.
agent: Okay, one email, with the dates in it. Fine. I'll wire it to the joiners who still have no tour done.

## D054 (2025-04-16)
agent: Saturday junior club for 11 to 15s: a parent has to be alongside each child normally. Does that still apply in the club?
owner: club lead has to run it, they can't have twenty parents hovering. insurer agreed it in writing
owner: starting a saturday junior club for 11 to 15s. for those sessions only, the club lead stands in for the parent, insurer agreed in writing. any adult left in charge of somebody else's child needs a current DBS check, no grace period.
agent: And I assume the DBS check lives somewhere on the person's record? I'll mark that as needed.
owner: yes do that

## D055 (2025-04-16)
agent: Who ticks the walkround off, desk volunteers? I can give them a button.
owner: desk are busy enough. better if it's the folks who actually do the tours, they know who's been round
owner: added a 'guide' role for the volunteers who do the showing round. they see the list of joiners still waiting and can tick them off, which is what switches the card on.
agent: A new role, then. I'll show them the waiting list.
owner: exactly, they get the list and tick people off

## D056 (2025-04-17)
agent: For the laser, do you want to let people bring their own sheet? I can add a free-text field for the material.
owner: tempting. then someone turned up with vinyl last week and i couldn't tell what it was
owner: only sheet bought from our own shelves goes under the beam, no bring-your-own. if we sold it we know exactly what it is.
agent: Okay, the material dropdown only offers what the shelves sell.
owner: if we sold it, we know what it is

## D057 (2025-04-19)
agent: A member cancels a class place. Is that always refunded, or does timing matter? Hosts might care, they're out of pocket for materials.
owner: depends when. hosts buy wood and stuff beforehand, they're stuck with it otherwise
owner: cancel a class place at least 48 hours ahead and the money goes back to the card it came from. later than that it doesnt, the host has already bought the wood.
agent: Okay. Refunds go back to the same card; I won't ask anyone for bank details.

## D058 (2025-04-20)
owner: someone at the desk read out loud who was on the cheap plan, awkward as hell
agent: Do you want that visible in the member list at all? Right now a plan column shows.
owner: i'd rather it didnt exist for anyone but the treasurer. i dont want a glimpse of it either
owner: who is on the hardship rate stays between them and the treasurer. it must never appear or be hinted at anywhere another person could look, people stop coming if they feel marked.

## D059 (2025-04-20)
owner: one of the hosts asked again how much their class made
agent: Do hosts get to see how a class did financially? I can add it to their page, but I'd want to know whether they see the totals of other classes.
owner: each host can see how much their class brought in, on their own page. they like knowing it matched what they spent.
agent: Okay, only their own classes. I'll keep it off the shared screens.

## D060 (2025-04-21)
agent: Juniors and tickets: do they get the same ticket types as adults, with the saws blocked on the age check?
owner: that relies on someone checking, and someone will forget one day. different approach
owner: juniors get their own junior ticket types: hand tools, soldering, 3d printers, sewing machines. nothing with a blade that spins. keeps the saw and lathe ban automatic instead of relying on someone remembering.
agent: Right, so no saw or lathe ticket can even be issued to them.
owner: simple. no ticket, no machine

## D061 (2025-04-22)
owner: people keep carrying half-built projects home on the bus, asked about storage again
agent: Want lockers in the app? I can add a rental page and a simple list of who has which.
owner: we've got a row of them along the back wall nobody uses properly. yes, here's the idea
owner: lockers along the back wall can be rented by the month, first come first served, twenty of them. people are sick of carrying half finished projects home on the bus.
agent: Okay, I'll start with the list page and leave prices and wording to you.

## D062 (2025-04-22)
agent: About the 32 amp sockets: you said welding is limited to quiet-power evenings. What about everything else on those sockets, like the kiln?
owner: same problem really, the breaker. the kiln and the rest
owner: quiet-power evenings are the only window when anything on a 32 amp socket other than the welder may be switched on. once on it can run through till morning.
agent: Good, I'll tie it to the calendar and see how it looks. I'll mention it on the equipment page as well, so the techs see the rule when they switch something on.

## D063 (2025-04-26)
agent: How should the locker fee show up for members? I could make it a separate payment each month.
owner: no, i think people lose track of extra payments
owner: the storage add-on is three pounds on top of the sub. it shows as its own line on the monthly pay screen and in the standing order amount people are told.
agent: Ok, so the standing order amount they're told includes it. It keeps the pay screen tidy. I can show the total on the pay screen next to the sub.

## D064 (2025-04-26)
owner: safeguarding lead rang me again about kids' names on shared screens
agent: Which screens show people at the moment? The desk tablet and the class list, mainly.
owner: so those. here's what she wants
owner: nothing that identifies a junior is ever visible beyond staff and that kid's own parent. shared views say 'junior' and thats all. safeguarding lead was very clear.
agent: Okay. 'Junior' it is, and I'll go through every shared view for places where a name turns up.

## D065 (2025-04-26)
agent: Locker codes: do you want me to show them in plain text on the admin page, so volunteers can help when people forget? Seems handy.
owner: no no. storing them plain is asking for it. who sees them is the real question
owner: combination codes are stored encrypted and shown only to the renter and to techs, for when a code is forgotten. not to desk volunteers.
agent: Understood, I'll build it that way. I'll keep the screen plain, one box for the code and a button to reveal it.

## D066 (2025-04-29)
agent: Reminders before a slot: one email, or a couple? I could do a day before and an hour before if you like.
owner: people complained two felt like nagging, someone said so at the last meeting
owner: booking reminders go out by email 24 hours before the slot. one reminder only, people said two felt like nagging.
agent: Understood. Good, less to build as well. I'll check what the email service allows for scheduling those.

## D067 (2025-04-29)
owner: bought a vented cabinet for the resin printers, delivery tuesday
agent: Great. Where does it go, and what's allowed to be printed in it? I'll set up the equipment list entry.
owner: by the back door. and not anything the member brings in
owner: the two resin printers live in the vented cabinet by the back door, and only store resin goes in them. the fumes are no joke in an unventilated room.
agent: Okay, I'll show the cabinet as its own place on the equipment page so people can find the printers.

## D068 (2025-05-02)
agent: Filament pricing: sold by the reel, or something smaller? Reels are easier for stock tracking.
owner: beginners balk at a whole reel, i've seen it. they just walk off
owner: filament is sold by the gram off the scale next to the printers and the app works out the price. whole reels were too big a commitment for beginners.
agent: A scale by the printers, then. The app takes the weight and does the sum. Prices will come out per gram, and I'll round to the nearest penny.

## D069 (2025-05-02)
owner: the waste drum by the back door is nearly full, someone needs to sort a collection
agent: Resin waste. Do we need anything in the app for disposal?
owner: yes, the drum fills up and then no one remembers. someone has to get a collection arranged
owner: hazardous waste pickup is booked quarterly for the cured slops and dirty alcohol, sixty quid a go. tech gets a reminder two weeks before so the drum is ready.
agent: I'll add a reminder for the tech.

## D070 (2025-05-06)
agent: Should the standard 3d printer ticket cover the resin printers too? They're the same family of machine, and it'd save a ticket.
owner: no. gloves, the wash station, spills, it's a different risk. different people trained on each
owner: separate ticket for the vat machines: covers gloves, the wash station and the spill kit. the ordinary 3d ticket doesnt include it.
agent: I'll add it as its own ticket type. Gloves and the spill kit will be listed on the ticket's description so the trainer knows what to cover.

## D071 (2025-05-06)
agent: Booking emails for juniors currently go to whatever address is on the profile, which for juniors is blank.
owner: kid read his own booking email over mum's shoulder and then complained about the wording
agent: That means the juniors get emails sent directly right now. Which way do you want to go?
owner: anything the system would send to a junior goes to the parent's inbox instead: confirmations, nags, the lot. the kid can read over mum's shoulder.
agent: So the parent gets all of it, including nags. Okay.

## D072 (2025-05-06)
agent: Any ideas to attract members? I could add a referral thing. Do you want it?
owner: ok, that's actually good. adverts never worked for us, three people came last month through a friend
agent: What should the reward be, and who gets it?
owner: refer a friend: when a new joiner names an existing member, both get five pounds on their store balance. cheaper than any advert we ever ran.
agent: Fair enough, I'll keep it simple, and the join form can carry the field for it.

## D073 (2025-05-09)
agent: Email on accounts: required or optional? I assumed optional for the older members.
owner: had two accounts with no email last week and couldn't reach either. i was going to leave it optional but the safety notices need an address that works
owner: an email address is required on every account and has to be verified before the first booking. no verified address, no bookings, simple. its how we know a notice will actually land.
agent: So a verification step before the first booking, got it.

## D074 (2025-05-09)
agent: Where does a new joiner say who referred them? Do you want it as a required field?
owner: required would put people off, a lot of them wont have anyone. somewhere small on the form
owner: join form has an optional 'who sent you' box that takes another person's member number. it is the only optional box on there apart from pronouns.
agent: Okay, I'll add it to the join form. I'll leave the box small and clearly marked as optional, so nobody feels they have to fill it.

## D075 (2025-05-09)
agent: Referral credits will show on balances, and the treasurer wants to check them somehow.
owner: she asked how she's meant to check them against what the store balances say
owner: on the first of the month the treasurer gets a list of the five pound thank-yous handed out for introductions, to check against what the store balances say.
agent: Ok. I'll make it a report on that day, and I'll take a look at how balances are stored so the list matches.

## D076 (2025-05-09)
agent: Can 3d prints run past closing time? A twelve-hour print would otherwise fail every night.
owner: i was going to say no, it's a fire thing. but the printers are in the steel cabinet and the committee is fine with it
owner: 3d prints can run overnight after we close, most decent prints take twelve hours plus. the printers sit in the steel cabinet so the committee is ok with it.
agent: Understood, I'll leave print jobs out of the closing-time rule.

## D077 (2025-05-09)
agent: The one-year clock on a ticket: when does it restart? When someone books the machine?
owner: someone could just book and not turn up, that doesn't show they can still use it
owner: the twelve month clock on a ticket restarts only when the reader on the machine sees your card during your slot. reserving alone does nothing, you have to actually turn up and use it.
agent: So I need the reader to log the card, not the booking.
owner: yes, only if they actually turn up and use it

## D078 (2025-05-12)
owner: filament farm died at ten last night, someone's 14 hour print, they were livid
agent: The bench sockets switch off at ten on a timer. Do you want a separate circuit?
owner: can't afford new wiring but one row can come off that timer
owner: the bench sockets all drop at ten pm on a timer. the filament farm's row is wired out of that, otherwise a long one dies at ten.
agent: Fine, I'll note it on the equipment page for the filament row.

## D079 (2025-05-13)
agent: Should the keyholder's opening checklist include checking the printers after an overnight run? I can add a step at the top.
owner: obviously, whoever opens finds the mess. it's the first thing, clear the beds, bin the spaghetti
owner: first item on the keyholder's opening checklist: clear the beds, bin the spaghetti, note any failure in the log. takes five minutes.
agent: Ok, I'll put it first on their list. Whoever opens ticks it off, so the log shows it was done.

## D080 (2025-05-13)
owner: flat upstairs complained again about the noise, second time now
agent: Which machines is it? I can limit machines by time of day on the calendar.
owner: planer and router mostly, and the thicknesser. so
owner: no planer, thicknesser or router after 8pm. the flat upstairs complained twice and i would rather keep the peace than argue decibels.
agent: Understood, I'll block those on the calendar after that hour. Ok, and I'll show the reason on the booking page so nobody thinks it's a bug.

## D081 (2025-05-14)
owner: flat upstairs again, polite email this time
agent: Do you want complaints from neighbours logged somewhere? Otherwise they just live in your inbox.
owner: desk has a short form for grumbles from next door: when, what was running, who took it. chair reads them monthly so we can show we take it seriously.
agent: Okay, I'll build it for the desk tablet. Do you want the form to ask anything beyond those, like who rang or knocked? Keep it short. I'll leave the wording to you once it's on the tablet.

## D082 (2025-05-16)
agent: Who does the cleaning at the moment? A volunteer rota? I could show the rota on the desk page.
owner: there is one, they keep skipping the toilets and the dust is silly. i've had enough
owner: hiring a cleaning firm for a weekly once-over, monday mornings before we open. volunteers kept skipping the toilets and the dust was getting silly.
agent: Okay. I'll take cleaning off the rota screen. I'll leave the toilets to the firm's checklist and not the app.

## D083 (2025-05-17)
agent: Welding bay slot length? You said the welding ticket is needed. I'd guess an hour a slot.
owner: welding takes longer than people think
owner: welding bay is bookable in ninety minute slots and needs the welding ticket. eight slots a day back to back from nine, so the last one is done by nine pm.
agent: Eight of those from nine gets us to nine at night. Okay. It gives the welders a decent chunk of time without anyone hogging the bay. I'll build the slots in the calendar tonight and you can have a look tomorrow.

## D084 (2025-05-17)
owner: cleaners need to get in before anyone else, alarm included, otherwise they're stuck on the step
agent: A special key, or a code on the pad? A fob is simpler to cut off if it goes missing.
owner: one special fob opens up and unsets the alarm mondays from six till eight in the morning, before anyone else can get in. it lives in their van.
agent: Understood. I'll set up the fob and the reader hours for it. The alarm firm will see a normal unset, nothing unusual on their end.

## D085 (2025-05-18)
agent: Class attendees: should they count in the headcount, or is the classroom separate? Might be neater to leave classes out.
owner: separate is tempting. then i did the sums on a full saturday. no
owner: people at a class count toward the live tally same as anyone, they tap in or get a desk pass. so a full classroom on a busy saturday can mean the reader goes red, thats correct behaviour.
agent: Good, no special exemption for classrooms. I'll let the reader go red. It'll look odd the first time someone has to wait for a class to empty, but the numbers need to be honest.

## D086 (2025-05-19)
agent: Is a home address part of the join form? It makes the form longer, and I think some people will find it intrusive.
owner: yes i know it's longer. council needs it for something, i'll explain another day
owner: join form asks for a home address: first line, town and postcode, all three required. yes it makes the form longer, leave it in.
agent: All three fields required, then. Do you want a lookup box for the postcode or just three plain boxes? Plain is quicker.

## D087 (2025-05-20)
owner: council grant stuff is stressing me out
agent: What do they need from us? I can add whatever field they want.
owner: a share of members from the borough, i keep forgetting the exact number. they check every quarter
owner: the council grant requires that at least sixty percent of our people live inside the borough, and they check it from postcode districts each quarter.
agent: Right. That's a number I can work out from what we hold, as long as the address is on file.

## D088 (2025-05-20)
owner: insurer's renewal form arrived, it's a monster
agent: What does it want from the incident log? I'll make sure the log has the fields.
owner: at renewal the insurer's questionnaire asks what corrective action followed each accident, and the safety officer answers it straight from our log.
agent: Then the log needs a what-we-changed field on every incident. I'll make it required, so she can read the answers straight off. I'll build it tonight and put a couple of sample incidents in so you can test it.

## D089 (2025-05-24)
agent: The engraver job form: free text for the material? I've left it as a blank box for now.
owner: no, thats how we end up with 'plastic' and then nobody knows what it was. so
owner: when a job is logged on the engraver the choices come straight from the stock records, nothing typed by hand, so we always know exactly what went under the beam.
agent: Understood. A dropdown fed from the stock records. That also means the stock records have to be right, which they should be anyway.

## D090 (2025-05-24)
owner: door controller panel showed lots of beeps last night, i couldn't tell why
agent: Should the door controller log refused taps? It's an extra table, but small.
owner: i'd think so, storage is cheap
agent: Is there anything specific you'd like to look at, or is it just for if something goes wrong?
owner: the door controller records refused taps as well as good ones: outside hours, dead card, unknown tag. costs nothing to store.

## D091 (2025-05-25)
owner: someone tried a lost card at the door yesterday! found it in the car park, i'm guessing
agent: The reader log shows it, but only if someone looks. Do you want an alert, and to whom?
owner: if a card that was reported lost gets tried at the door, the keyholder on shift gets an alert straight away. someone found one in the car park and tried their luck.
agent: Okay. Message goes out as soon as the tap is refused. I'll check what the door controller sends when it refuses a tap, to see what it tells me.

## D092 (2025-05-26)
owner: techs asked how much the bandsaw gets used, no idea
agent: Do you want any usage numbers per machine on the equipment page? The readers already log taps.
owner: each machine reader keeps a run-time counter, added up from tap-on to tap-off. it shows on the equipment admin page per machine.
agent: Ok, per machine on the equipment admin page. I'll check how the readers report taps before I do the sums. The techs will like not having to guess.

## D093 (2025-05-31)
agent: Extractor filters, how often should they be swapped? Right now it's whenever someone remembers.
owner: nearly failed the inspection because they were clogged. so
owner: extractor filters get swapped every two hundred hours of use, summed from the woodshop readers, and the tech gets an alert at one eighty. clogged filters were why it nearly failed the inspection.
agent: Ok, I'll sum the hours from the woodshop readers. That should stop it sneaking up on anyone. I'll draw the counter on the equipment page too, so it's easy to see how close each one is.

## D094 (2025-05-31)
owner: one of the members said they'd return it in the same state, then it came back without a handle
agent: I could keep a note on the loan. Or photos, but that takes longer.
owner: desk photographs every library tool as it goes out and again when it comes back. two seconds on the tablet, and the pictures sit on the loan record.
agent: Good, the pictures sit on the loan record, not on the member's profile. The tablet should be quick enough for the desk, I'll check how it feels on the real one.

## D095 (2025-06-01)
agent: Kiln: what days and time should I put on the calendar? The ceramics group asked for something standing.
owner: i was going to leave it open, but the booking gets messy and the kiln is on the 32 amp socket by the back door
owner: kiln firings start monday and thursday at half six, ceramics group has the standing booking. twelve pounds a firing split by shelf space. the kiln is on the 32 amp socket by the back door.
agent: Fine. I'll put it on the calendar as a standing booking.

## D096 (2025-06-02)
agent: Who sets the seat count on a class? I was going to have you set it for every class.
owner: hosts keep ringing me to ask how many they can take. let me think
owner: hosts set the seat count for their own class when they create it. they know how many stools fit round their bench better than i do.
agent: Ok, a field on the create-class page. I'll keep the label plain, something like seats, so hosts don't have to guess.

## D097 (2025-06-04)
agent: Can the app charge saved cards, say for monthly subs? It would cut the chasing. I'd just keep the card on file.
owner: no! we had a dispute with the bank last year. still bugs me
owner: we never take money off anyone without them pressing a button at that moment. no pulling from saved details, ever. thats why subs are a standing order or a monthly pay button. one dispute war with the bank was enough.
agent: Understood. A button they press every time. I'll make the standing order setup page clear and the monthly pay button big, so no one misses it.

## D098 (2025-06-05)
agent: Bounce handling is next on my list. A few mails to dead addresses would fail silently right now, and nobody would notice.
owner: got a bounce on one of the reminder mails yesterday, so it happens
owner: when mail to someone bounces, their account is frozen for new bookings until they fix the address at the desk or in their profile.
agent: Right, I'll build it that way. I'll check how the mail provider reports bounces first, since that decides how I detect it.

## D099 (2025-06-05)
agent: Junior profile: what else do you need to record? Name and date of birth are there already.
owner: how they're connected to the adult. people keep saying aunties and grandparents turn up with them
owner: each junior profile records how the account holder is related to them: parent, legal guardian, or other relative. picked from a dropdown when the profile is made.
agent: Dropdown it is. I'll keep the three choices fixed, so the list doesn't turn into free text.

## D100 (2025-06-08)
owner: tool library's got a few things out, all on a handshake, and i'm nervous about it
agent: Tool library deposit: a charge, or a hold on the card? I can do either through the processor.
owner: charging then refunding is a faff, fees as well. no thanks
owner: deposit for a take-home loan is a hold on the card, not a charge, forty pounds, released when the thing comes back. nothing to refund and no fees for us.
agent: Okay. I'll let the processor handle the hold; I won't touch any card details.

## D101 (2025-06-08)
agent: Top-up screen is up on the tablet. Right now it has a free-text amount box with a keypad, and the keypad takes up most of the screen. I could add quick buttons for 5, 10, 20 and 50 above it if you want faster.
owner: hmm maybe, the keypad does look clunky on that little tablet
owner: top-up is two buttons, ten pounds or twenty. no typing amounts, keeps the screen simple and the processor fee sensible.
agent: Okay, I'll rip the keypad out and make the two buttons big. Dropping the quick-amount idea.

## D102 (2025-06-08)
agent: The ticket clock already starts from a tap at the machine reader. Slots currently stay held for the whole booked period even if nobody shows.
owner: yeah thats the problem, tuesday the lathe sat idle all evening while two people were asking at the desk
owner: no tap at the machine reader within 15 minutes of the start means the slot is released to others and logged as a no-show, same tap the ticket clock uses. three in a month is a week's booking ban.
agent: Got it. I'll wire the release to the same reader event and write the no-show to the booking log.

## D103 (2025-06-09)
agent: Quick question while I'm in the cancel flow: do you want a cutoff, say 24 hours before the start, after which cancelling counts against the member?
owner: was thinking that yeah, 24h feels normal. but then people just dont turn up instead
owner: you can cancel a machine booking right up to the start with no penalty. an empty slot someone else can grab beats a sulky no-show.
agent: Fair, no cutoff then. Cancel button stays live until the slot begins.

## D104 (2025-06-11)
agent: I'm building the ticket check on the booking form. A member with a woodshop ticket, does that cover any machine in the woodshop?
owner: ha no. had a lad last week saying he was fine on everything in there because he did the planer
owner: a ticket is per machine, not per room. having the bandsaw ticket says nothing about the table saw, they are different ways to lose a finger.
agent: Understood. The check will look up the specific machine being booked.

## D105 (2025-06-12)
owner: two members asked me at the open night about pronouns on their profile. nothing urgent, just mentioned it
agent: Easy to add to the profile form. Do you want it required?
owner: god no, that would annoy half of them. and who sees it matters too
owner: pronouns field on the profile, optional, shown to desk volunteers and trainers only. a couple of members asked and its a small thing to do.
agent: Fine, I'll add it as a plain text field.

## D106 (2025-06-13)
owner: found about forty cards in the desk drawer today, no idea whose, half of them probably dead members
agent: The card list does show last-used dates, but nothing acts on them. Want me to add a report of stale cards for the desk to chase?
owner: nah nobody will read a report, they never do
owner: a card that hasnt been used for six months gets switched off automatically and the desk can switch it back on. fewer live cards floating around in drawers.

## D107 (2025-06-15)
agent: For the family plan page I need to know who counts as family. People will ask about grandparents, adult children living at home, partners' kids from before.
owner: yeah the chair got asked about an adult son at home last month. keep it tight
owner: family plan covers two named adults at the same address and their own kids under 18. each adult gets a card, juniors dont get cards at all.
agent: Okay. I'll build the form around two adult slots and a list of kids. Cards print for the adults only.

## D108 (2025-06-15)
owner: keyholder spent twenty minutes last night checking the back room for a day pass guy who'd gone home hours before
agent: Desk passes currently don't expire on their own, they just sit open until someone taps out. I can show them on the tablet if you like.
owner: yeah that, but also theyre not meant to live past the day anyway
owner: desk passes die at closing whatever happens, and the tablet lists any pass not tapped out by quarter to ten so the keyholder can go and find them.
agent: Right, expiry and the list both then. Building both now.

## D109 (2025-06-16)
agent: The near-miss form asks for your name at the top and it's mandatory. Someone told Priya they skipped logging one because of that.
owner: i did wonder. makes people clam up, i certainly would
owner: near misses can be logged without saying who you are. we learn more from the ones people are embarrassed about. the machine and what happened are still required.
agent: Okay. Name stays on the form for people who want to give it, otherwise it just records the report.

## D110 (2025-06-19)
owner: the stock count has been a mess, nobody knows whose turn it is
agent: I could rotate it through a rota of volunteers and email whoever's up. Or just ask the treasurer to do it every month.
owner: treasurer already does too much. just whoever happens to be there
owner: store stock is counted on the first sunday of the month by whichever tech is in. differences over twenty pounds go to the treasurer.
agent: Okay, I'll add a count screen the tech can open and a variance figure at the bottom.

## D111 (2025-06-20)
agent: Booking confirmations currently go out in a nightly batch, which is why Dan got his at 2am for a slot he booked at lunchtime. And every cancellation sends its own email as well, so people get two messages for one change of mind.
owner: the 2am thing is just silly. a calendar file would be handy too, half of us live in our phone calendars
owner: booking confirmation email goes out straight away with a calendar attachment. no separate email for cancellations unless someone else cancelled it for you.
agent: Okay. I'll send on save and attach the .ics, and take the cancel template out of the flow.

## D112 (2025-06-21)
owner: just rewrote the privacy page, took ages. be good if you could check it matches what the app does
agent: Sure. I'll read it against the tap logs. Anything in it that you'd want to treat differently from before?
owner: one thing. i put in a line about door records and honestly people signed up reading that line
owner: privacy notice now promises we hold no trail of when anybody came and went beyond ninety days. people joined on that wording so it is a promise, not a setting.
agent: Understood, I'll check the logging against that sentence first.

## D113 (2025-06-23)
agent: Desk screen is rendering the full member profile for volunteers at the moment, including billing tab. That seems like too much.
owner: yeah the billing tab is none of their business. an address even less so
owner: desk volunteers can see names, whether subs are paid up, tickets and todays bookings. they cant see payment history or home addresses.
agent: Okay, I'll trim the desk view to that. Anything else needing a tick box can wait.

## D114 (2025-06-23)
owner: last week the sewing class ran for one person. host was gutted, she'd bought fabric
agent: Do you want a minimum number for classes, then? And a deadline for deciding?
owner: something like that, i think four is about right. one week out gives time to do something else
owner: a class needs at least four booked a week before or the host can pull it. everyone booked gets told straight away so they can plan something else.
agent: I'll build it as a button on the host's page, and the email goes through the usual booking mail.

## D115 (2025-06-24)
agent: Do I need to build a self-service export for members who ask what data we hold on them?
owner: two people have ever asked. no. but the legal side matters, theres a deadline
owner: people can ask for a copy of what we hold on them and the chair has thirty days to send it. we do it by hand for now, there have been two requests ever.
agent: Okay. I'll skip the export button and put a short note in the admin docs on how to pull a member's records.

## D116 (2025-06-25)
agent: Marking a machine out of order currently just shows a red banner. Bookings stay on the calendar, so people can still turn up.
owner: ugh yes. ellie turned up for the bandsaw tuesday and it had a tape cross on it
owner: a machine marked out of order drops its future bookings and emails the people affected. better than turning up to a taped-off bandsaw.
agent: Right. When the tech flips the status, I'll drop the bookings from now on and mail the owners.

## D117 (2025-06-25)
agent: Library loans: should a member be able to have several loans open at once? My draft has no cap at all, you can add tools to your account until the shelf is empty.
owner: no cap would end in a mess. someone would walk off with the whole drill set to do his kitchen
owner: one loan at a time per member, up to three tools on it. the library is forty tools, not a hire shop.
agent: Okay, I'll enforce it when the volunteer does the checkout at the desk, so the screen refuses the fourth tool.

## D118 (2025-06-26)
owner: the laser keeps getting the wrong settings, people guess at the power for plywood and scorch it
agent: I could show a settings cheat sheet on the booking page, static, written by the techs.
owner: better if it learns from what people actually used. job form should ask
owner: laser job form: before starting you pick material and thickness from a dropdown, and that gets logged against the booking so we build up a settings library.
agent: Okay, dropping the cheat sheet. Dropdowns go on the job form.

## D119 (2025-06-27)
agent: Junior club bookings: do parents book for the kids, or do the kids have their own logins?
owner: parents. we dont do accounts for kids. capacity is what worries me, last time we had fourteen
owner: junior club is capped at eight kids per session with two leads minimum whatever the number. parents book the place from their own account.
agent: Fine, capacity is a simple counter on each session, and I'll show the lead count too.

## D120 (2025-07-05)
owner: laser is a war zone again, someone booked three hours back to back saturday
agent: Is the slot length meant to stay at 30 minutes, or should it change for the laser?
owner: thirty is too short for anything real. make it longer and stop the hogging
owner: laser slots are one hour, max two in a row per person per day. it is the most fought-over machine we own.
agent: Okay, I'll set it on the laser's record and add the daily limit.

## D121 (2025-07-05)
agent: Refund flow is nearly done. Right now the treasurer can approve a refund she raised herself, and a tech can approve a waiver for his own induction. The screens don't care who is on either side.
owner: ha. that is exactly how we got in trouble in 2022, i remember the audit meeting like it was yesterday
owner: nobody approves a thing that benefits themselves. a second pair of eyes every time: refunds, waivers, sign-offs. the 2022 audit burned us on exactly this.
agent: Understood. I'll make it a general check at the approval step, not something bolted onto refunds alone.

## D122 (2025-07-07)
agent: The committee screens are all visible to every committee role right now. Do you want me to split that up?
owner: yeah the chair was nosing round the payments page last week, no harm but not right
owner: treasurer is the only role that sees payment history and the bank matching screen. chair can see totals but not who paid what.
agent: Okay. I'll hide those two screens behind the treasurer role and show the chair a totals panel.

## D123 (2025-07-07)
owner: we've got a trainer who did his ticket three weeks ago and is already running inductions
agent: Is there a rule for who can train? At the moment any ticket holder can be added to the list.
owner: not yet, theres a gap. i want it proper
owner: trainers are members who have held the ticket for that machine at least a year and been approved by the safety officer. approval is per machine too.
agent: Okay, I'll add the approval step to the safety officer's screen.

## D124 (2025-07-07)
agent: Calendar slots currently show the booker's full name. Joy said that's too much, and someone else asked if it could just be blank so nobody knows who booked what.
owner: blank is useless, you cant ask someone for a swap. but full names feels like a lot, and the kids on there are another thing
owner: the calendar shows first name and last initial of whoever holds a slot, so people can ask about swapping. juniors' slots just say junior.
agent: Okay. I'll format the label that way and special-case the junior sessions.

## D125 (2025-07-09)
owner: ive been wanting stickers on the machines for ages, scan and get the manual
agent: Do you want the sticker to link to the manual file directly, or to a page?
owner: page. it should say if its broken too. and who to ask
owner: every machine gets a qr sticker linking to its page: manual, current status, who to ask. techs print them from admin.
agent: Okay. I'll generate the code from the machine's page address, and add a print button to admin.

## D126 (2025-07-09)
agent: CNC router record created. Which category? It could go in its own, or metal, or wood.
owner: its in the shop now, bolted down. i was going to call it a category of its own but then it throws dust everywhere
owner: cnc router is installed. it goes in the woodshop category like the saws since it throws as much dust as any of them, so it counts against the same two-at-once limit.
agent: Right, so nothing new needed on the limit, it just takes a place in that one.

## D127 (2025-07-09)
agent: Store purchases at the desk: if someone's balance is 50p and the item is a pound, do I let it go through and bill the difference later, or stop it at the till?
owner: had that exact question from sam last week, he honestly thought we ran a tab for people. we dont
owner: store balance cant go negative. if you are fifty pence short you top up first, the cupboard isnt a tab.
agent: Okay, the buy button stays blocked until the balance covers the price, and the screen says how much is missing.

## D128 (2025-07-13)
owner: had a guest last night try to have a go on the drill press while his mate watched. tech stopped him
agent: Right now guests are just a check-in type. They don't have any machine restrictions enforced in the app.
owner: should have. host being next to them doesn't change it
owner: guests are free but cant touch any machine, not even with their host standing there. they are here to look and maybe sign up.
agent: Okay. I'll block guest bookings and the machine tap.

## D129 (2025-07-13)
agent: Events page: all classes are members-only at the moment, you have to log in to see them.
owner: the chair wants the public to see what we run. but some are just for members, like the safety refreshers
owner: classes can be members-only or open to the public, the host picks. public ones show on the website without logging in.
agent: Okay, I'll add a switch to the class form and an unauthenticated listing for the public ones.

## D130 (2025-07-15)
owner: chair keeps sending the newsletter from her own email, bcc'ing everyone. it's a mess
agent: We could send it through the app. Should it be a regular thing, or more of an occasional one?
owner: monthly i think, and just the one
owner: one monthly newsletter about the space itself, written by the chair, with an unsubscribe link. thats separate from booking emails which you cant turn off.
agent: Okay, I'll add a compose screen for the chair and unsubscribe handling.

## D131 (2025-07-15)
agent: Incidents can stay open indefinitely at the moment. There are three still open from last year on the list, with no notes at all on them.
owner: yeah i saw those. nobody ever closes them because nobody feels it's their job. it needs a deadline and somewhere committee can see it
owner: the safety officer has to close each incident with a note within fourteen days, and open ones show on the committee dashboard as a count only.
agent: Okay. I'll add the due date and put a counter tile on the dashboard.

## D132 (2025-07-17)
agent: Do you want members to be able to check library tools out themselves with a scan on the tablet by the shelf? I can have that ready in a day, it's only a barcode and a button.
owner: love the idea honestly, it'd save the desk so much faff. but we lost a mitre saw that way two years ago
owner: library tools get checked out and back in at the desk only, by a desk volunteer. no self service, things walked.
agent: Fine, volunteer screens only, and I'll hide the scan buttons from everyone else.

## D133 (2025-07-17)
owner: insurer wants the ticket list again, the safety officer spent a weekend doing it in excel
agent: I can add an export button. What fields does the insurer want?
owner: who, which machine, which trainer, when. and its the whole history, not just who's here now
owner: once a year the safety officer exports all tickets with trainer and date for the insurer's audit. one csv, and it has to include people who have since left.
agent: Okay, I'll include lapsed members too.

## D134 (2025-07-20)
agent: When a lapsed member rejoins, they get a fresh account right now, because the join form always creates a new one. So there's a duplicate with a new number and no history.
owner: thats what happened to mark, he ended up with two numbers and lost his tickets. took the safety officer an evening to sort out
owner: someone who comes back after lapsing just pays and the old account wakes up, same member number, same history. no second join form.
agent: Okay. I'll match on the old account when someone pays and skip the form entirely.

## D135 (2025-07-21)
owner: treasurer is chasing standing orders by hand every month, it's a slog
agent: I can send a reminder email if a payment hasn't shown by a certain day. Should it also do something to the card?
owner: yes eventually, otherwise nobody pays. one reminder first though, polite
owner: if a standing order hasnt arrived by the tenth the member gets one polite email, and on the twentieth the card stops opening the door until its sorted.
agent: Okay, I'll hook it to the bank matching run.

## D136 (2025-07-21)
agent: Junior sessions: the parent supervision rule is written on the junior form as 'present in the building'. Is that what you want enforced?
owner: thats too loose, the kitchen is in the building. had one on the router with the mum making tea
owner: the parent has to stay within arm's reach while a junior is on any machine, not in the kitchen with a coffee. trainers can end the session if they wander.
agent: Okay, I'll update the wording and add a way for trainers to end it.

## D137 (2025-07-22)
owner: printers are my favourite problem, somebody started a 30 hour benchy overnight
agent: How long should a 3D print slot be, then? And does it matter if the owner isn't there?
owner: per print, theres no standard length. owner should be around at the start in case it jams
owner: 3d printer slots are booked by the print, up to 24 hours, and the booker has to be in the building to start it.
agent: Okay. Day-long cap, noted.

## D138 (2025-07-24)
agent: Before launch: the hosting default keeps web logs forever, and the page template has an analytics script wired in. I didn't put it there, it came with the starter. Nothing is loaded yet though.
owner: ugh. i really dont want to be watching our members browse, we're a makerspace, not an ad network
owner: the server keeps ordinary web logs for fourteen days for debugging and then they rotate away. no analytics trackers on the site at all.
agent: Okay, I'll strip the analytics script from the template and set the log rotation on the server.

## D139 (2025-07-26)
agent: Youth lead is a checkbox the chair ticks on a volunteer's profile right now. Anyone can have it, and nothing checks any paperwork behind it. There's a spare date field next to it that's unused.
owner: yeah that spare field should drive it. the chair forgot to check a certificate once and thats a real problem if something happens
owner: youth lead is a flag on a volunteer's profile and it only switches on once a DBS certificate date is entered and still in date. no date, no flag, whoever they are.
agent: Okay, I'll make the flag computed from the date field instead of a box anyone can tick.

## D140 (2025-07-27)
owner: had a call with the safeguarding person from the council yesterday, they want a named lead for the space. long call, lots of forms
agent: Is that the same as the youth lead role, or a new one? I'm asking because it changes the role list.
owner: different, the youth lead runs sessions and this is oversight. new role
owner: adding a safeguarding lead role. sees junior profiles and the parents attached, and gets told when an incident involves a junior, blanked like for everyone else.
agent: Okay, I'll add it alongside the other roles on the chair's screen.

## D141 (2025-07-30)
agent: Class scheduling lets me put two classes in the classroom at the same time and happily saves both. Should the app block that? I haven't added any room records beyond the names yet.
owner: yes! we double booked the textiles corner last month and two groups just stood around looking at each other
owner: a class cant overlap another class in the same room, the app checks. rooms are classroom, textiles corner and the yard.
agent: Okay, I'll check on save and seed the three rooms.

## D142 (2025-07-31)
owner: someone emailed asking if we're open christmas day, i said yes it's the same
agent: I don't have any holiday calendar in the card hours. Should I add one, with bank holidays as closed?
owner: no, we don't close for them, weirdly the busiest days
owner: bank holidays are normal days, same card hours. the only closed day is the annual deep clean which the chair announces a month ahead.
agent: Okay, one special closed date then, nothing else in the hours config.

## D143 (2025-07-31)
agent: When a ticket gets near its expiry I can email the holder. I've got a draft that just says the ticket is expiring, nothing else. What should it actually tell them?
owner: something nudging them to actually come in and use the machine. most people let it lapse out of laziness, they dont even realise
owner: thirty days before a ticket is due to lapse the holder gets an email saying book a slot and use the machine or you will need a re-check.
agent: Okay, I'll write the template that way and keep it short.

## D144 (2025-08-03)
owner: desk people keep asking how to take a card for a replacement fob, we've no way to
agent: I can hook up the card reader. Should payments be recorded under the volunteer who took them?
owner: no, they'd be on the hook if something went wrong. just the space
owner: desk takes card payments on the little reader for replacement cards and day-to-day odds. the reader is logged in as the space, not as a person.
agent: Fine, one shared login for the reader.

## D145 (2025-08-03)
agent: Offcuts: store sheets are charged by the sheet at the desk. I wondered what the leftover bits do after a laser job, whether they should show up in stock somewhere.
owner: there's a bin by the laser already and people pinch bits out of it all the time. nobody keeps a count and i dont want them to
owner: offcuts from store sheets go in the free bin by the laser and anyone can use them, since they started life on our shelves.
agent: Okay, no charge and no tracking on those.

## D146 (2025-08-03)
owner: three people have told me the calendar is bust because the woodshop shows greyed out and they can't click anything
agent: It's the two-machine limit kicking in. The cells grey out and I did put a tooltip on them, but it only shows on hover.
owner: tooltips on a phone, no. nobody is going to find it
owner: when the woodshop is full the calendar says so in words, 'two machines already running', instead of just greying out. people thought it was broken.
agent: Okay, I'll render the reason text inline.

## D147 (2025-08-07)
agent: The new enamelling furnace is on a 32 amp supply. Where should it go in the calendar? I can see it being confused with the kiln, they're both heat and both in that corner.
owner: yeah it trips the whole board if the kiln is on too, we found out the hard way on friday
owner: the new enamelling furnace also goes on a 32 amp socket so same rule, quiet-power evenings only. book it through the ceramics calendar for now.
agent: Okay, I'll put it on that calendar with the same time restrictions for now.

## D148 (2025-08-08)
agent: Do you want birthday emails going out? Date of birth is on the join form for the junior check, so the data is already sitting there and it would be a few lines.
owner: i was thinking about it earlier, a bit of fun for people. but no, that's creepy, we hold dob for a reason
owner: we dont send birthday emails or show ages anywhere. date of birth is only ever shown to the member themselves on their profile.
agent: Okay, I'll hide it from every admin screen and take it off the member export columns.

## D149 (2025-08-08)
owner: incident form has a photo upload but a volunteer attached a picture of someone's hand last month. awful, they had blood all over
agent: I can remove the photo upload altogether if that's easier, and keep it to text.
owner: photos of the machine are really useful, we spotted a loose guard from one. the person isnt
owner: photos can be attached to an incident report but never of the injury itself, only the machine and the area. safety officer deletes any that break that.
agent: Okay. I'll add a delete button on the safety officer's page.

## D150 (2025-08-09)
agent: Library checkout: I'm adding the check for item availability at the desk. Is there anything about the member that should stop a loan, or is it just whether the tool is on the shelf?
owner: oh yeah, overdue stuff. nobody had a clue who had the drill for three weeks, it was in someone's garage
owner: a member with an overdue loan cant start a new one. obvious, but the old spreadsheet let it happen constantly.
agent: Okay, the desk sees a warning and the checkout button is disabled.

## D151 (2025-08-10)
agent: Email templates are HTML with a header banner image and a few icons for the buttons. They look nice on desktop, I checked them in two clients and they hold up.
owner: most of ours get opened on a phone though, im always reading mine in the car outside. the images never load there and it just looks broken
owner: every email has a plain text version and no images except the logo. half of them get read on a phone in a car park.
agent: Okay. I'll rebuild the templates with a text part and keep the logo only.

## D152 (2025-08-11)
owner: the bandsaw blade snapped yesterday and nobody could tell me when it was last changed, the techs have a notebook but it's in the tool cage
agent: I can add a maintenance log to each machine's page. Is that something members should see, or only the techs?
owner: yes, and let people see the recent ones, it builds trust in the kit
owner: techs log maintenance against the machine: date, what was done, parts. the page shows the last three entries to everyone.
agent: Okay, I'll build the entry form for techs now.

## D153 (2025-08-11)
agent: Billing: do you want subs due on each member's join anniversary, or all together on the same day? Rolling dates are more complicated to chase, but members might prefer them.
owner: the treasurer would go mad with rolling dates, she already does the bank matching by hand and swears at it every month. same day for everyone
owner: subs are due on the first of the month whenever you joined. the first month is charged by the day so nobody feels robbed joining on the 28th.
agent: Okay. And I'll prorate the first month.

## D154 (2025-08-11)
owner: new people never know who is in charge when they arrive, they hover by the door
agent: I could put a 'today's keyholder' box on the home page, from the rota.
owner: good, and the keyholders are the ones who open up and lock up anyway
owner: keyholders open and close. the app shows who is rostered today on the front page so people know who to find.
agent: Okay, pulling it from the rota.

## D155 (2025-08-12)
agent: The tally on the tablet shows names of everyone currently in, a table of fifteen or so. It looks tidy when it's quiet. I've put it by the door like you wanted.
owner: someone saw it from the door last night and said hmm, everyone can read that. which they can, it's by the door
owner: the live tally shows on the desk tablet as a number out of thirty with a bar. no names on that screen, its visible from the door.
agent: Okay, I'll switch it to a count and a progress bar.

## D156 (2025-08-12)
owner: bit worried about the public classes, strangers turning up and we've no idea who they are. what if one gets hurt in the yard
agent: I can require a name at booking. What about an emergency contact?
owner: yeah, same as for members. and the host needs it in advance, not on the day
owner: public classes still need every attendee's name and an emergency contact before the day. the host gets the list the evening before.
agent: Okay, I'll email the list in the evening batch.

## D157 (2025-08-14)
agent: Ticket inductions at the moment use the same booking as a class, with a fee field and a big capacity box. It works but feels wrong, people are paying to be told how a saw works.
owner: inductions are different, they're tiny. just the trainer and one or two others, no charge
owner: ticket inductions are booked like classes but are free and one to one or one to two. the trainer signs off in the app there and then, or doesnt.
agent: Okay, I'll make an induction type with a sign-off button for the trainer.

## D158 (2025-08-14)
owner: solicitor asked how long we keep accident records, i had no answer. she said she'd be asked in any claim and i looked like an idiot
agent: Is there a standard? I can put a retention timer on incident records and show it on the safety officer's page.
owner: seven years generally, but for children it's different, she told me on the phone
owner: incident reports are kept seven years, then the safety officer reviews and deletes. longer for anything involving a junior, solicitor's advice.
agent: Okay, I'll flag junior incidents so they're left out of the review.

## D159 (2025-08-15)
agent: The laser job form pulls its sheet stock from the store list, so every sheet in the cupboard shows up as a choice. That includes things like PVC and some coated board.
owner: yikes, PVC in the laser is a no, toxic fumes. the extraction isn't built for that
owner: stock records get a 'beam safe' tick box, and only ticked items show as choices for an engraver job. plywood with unknown glue stays unticked until a tech checks the datasheet.
agent: Okay, a tick box on stock items, and the form only offers ticked ones.

## D160 (2025-08-15)
agent: Store scanning: every item is scanned on its own at the desk. For screws and washers that's a lot of beeps and the volunteers have started to dread it.
owner: they do hate it. a single washer costs less than the time to scan it, the maths is stupid
owner: anything in the store under fifty pence is sold in bags of ten. nobody is scanning a single washer. it just isnt worth it.
agent: Okay, I'll set bag quantities on those items.

## D161 (2025-08-15)
owner: couple at the last induction shared an email address and it was chaos, one got the other's ticket confirmations and couldn't work out why
agent: Two accounts on the same email works right now. Login emails go to both, so either could get into either.
owner: that wont do at all, it's a mess for the desk too
owner: one account per email address. couples who share an inbox have to sort that out between them, the system needs to know who it is talking to.
agent: Okay, I'll add a uniqueness check to the join form.

## D162 (2025-08-17)
agent: Laser bookings are open to anyone with the ticket at the moment. Do you want any check on top of the ticket? I wasn't sure whether that's enough.
owner: thinking about it, people book and then can't afford the sheet and just don't use it. it blocks the slot for nothing, it happens most weeks
owner: laser bookings need the laser ticket and a store balance of at least two pounds, since you will be buying sheet anyway.
agent: Okay, I'll add the check in the booking validation.

## D163 (2025-08-17)
owner: booked a class in the yard in february last year. nobody turned up, rightly, it rained sideways and the host went home
agent: I can restrict the yard by month on the room record. Do you want that?
owner: summer, roughly, that's when it works
owner: the yard can only be booked for classes between april and september. nobody learns anything standing in sleet. i tried once, never again.
agent: Okay, I'll add a season setting on the room.

## D164 (2025-08-17)
agent: For damage bills, should I take them out of the member's store balance automatically? It'd be quick for everyone, no chasing, and the balance is right there on screen.
owner: tempting since it would be quick, but people hate finding money gone from their account without warning
owner: damage and loss bills go out as an invoice with a pay link the person settles themselves. we dont deduct from balances or deposits behind anyone's back.
agent: Okay, I'll generate an invoice with a payment link and leave balances alone.

## D165 (2025-08-18)
owner: keyholder overslept on thursday, ten people outside for half an hour in the drizzle, quite a few grumbling at me
agent: I could send a warning if nobody has tapped in by a set time. Who should get it, and when?
owner: chair and rota lead. half eight, the doors open at nine
owner: if no keyholder has tapped in by half eight the app emails the chair and the rota lead. members were standing outside in the rain guessing.
agent: Okay, a scheduled check against the first keyholder tap.

## D166 (2025-08-18)
agent: A borrower is disputing a damage bill for a tool library item and has emailed the committee. Who should look at it? Right now it goes into a general inbox.
owner: treasurer, she's the one chasing it. and i want her to look at before and after pictures, not just words
owner: when a borrower disputes a damage bill the treasurer compares the before and after pictures. without both we drop the bill, thats only fair.
agent: Okay, I'll show both photos side by side on the dispute screen.

## D167 (2025-08-19)
owner: one of our trainers moved away and is still listed, got booked for an induction last week. the member waited an hour for nobody
agent: I could drop trainers who've been inactive off the list automatically. How long is inactive?
owner: a year and a half. and the safety officer decides about reinstating them
owner: a trainer who hasnt run an induction in eighteen months drops off the trainer list until the safety officer puts them back.
agent: Okay, scheduled check for the trainer list.

## D168 (2025-08-19)
agent: I've set up the door tap job. It currently deletes raw taps after a year, since I wasn't sure what you wanted and didn't want to delete too soon.
owner: way too long, the privacy page says three months and there are snapshots too, those count
owner: raw door taps are wiped by a nightly job once they are sixty days old, so even the oldest snapshot stays inside the ninety. no archive copy kept on the side.
agent: Okay, I'll change the job and drop the archive step.

## D169 (2025-08-20)
owner: someone's print came out as spaghetti on saturday and he said it shouldn't be charged because it failed. got quite shirty about it
agent: Should failed prints be free, or weighed as usual? I can do either.
owner: weighed. i did think about letting it go but then we'd have people re-running it
owner: failed prints still get weighed and paid for. the filament is gone either way, and it stops people printing a third benchy for luck.
agent: Okay, no special case for failures then.

## D170 (2025-08-22)
agent: Login for committee roles is the same as everyone else's at the moment. I could add something stronger on top for some roles. Do you want that, and for who?
owner: those two can move money or see everything, a stolen laptop would be a nightmare. others just view stuff
owner: treasurer and chair logins need a second factor from an authenticator app. everyone else is fine without. those two logins can move money or see everything, so its worth the faff.
agent: Okay, authenticator codes for those two roles at login.

## D171 (2025-08-22)
owner: a member asked me privately about a reduced rate and was really embarrassed, said she'd rather not ask at all if people would know
agent: I can add a hardship form. Who should see the applications?
owner: the treasurer only. committee all know each other, it'd be round the pub in a day
owner: hardship applications go to the treasurer alone through a private form. no committee vote, no list, and the approval email doesnt name the rate in the subject line.
agent: Okay, the form goes to her inbox only and the approval email subject stays generic.

## D172 (2025-08-23)
agent: When an incident is logged against a machine, who gets notified? Right now it's just the safety officer, as soon as the form is saved. I can add more people.
owner: the tech should know too, they're the ones who can actually inspect the thing
owner: if an incident involved a machine the tech gets told at once and decides whether to mark it out of order. not the safety officer's call alone.
agent: Okay, I'll add the tech to the notification and put the out-of-order switch on that screen.

## D173 (2025-08-23)
owner: reminder emails have got long, i found a class advert at the bottom of a booking reminder yesterday and thought, who put that there
agent: That's the footer block from the shared template, I added it when the newsletter went in. I can pull it out of the reminders.
owner: yes, just the facts, nobody wants the rest in a reminder
owner: reminder emails say the machine, the time and what ticket is needed, nothing else. no tips, no adverts for classes.
agent: Okay, trimming the template to those three things.

## D174 (2025-08-24)
agent: Library tool records have a name and a barcode. I wondered whether to add a value to each, for the damage bills, or whether you're happy to just agree it case by case.
owner: a number is better. but what we would pay to replace it, not what it cost new, people would be shocked at a shiny new price
owner: each library tool has a barcode and a value on its record. the value is what we would pay to replace it second hand, not new.
agent: Okay, one number field per tool.

## D175 (2025-08-26)
owner: junior club drop off was chaos, parents waving from cars and kids walking in alone
agent: I can add a sign-in sheet on the desk tablet for juniors. Does the parent need to do it?
owner: has to be a parent, in person, at the desk
owner: parents have to sign their kid in and out of junior club at the desk in person. no waving from the car.
agent: Okay, sign in and out both.

## D176 (2025-08-26)
agent: Photos on profiles: at the moment the upload is optional and about a third of people skipped it. The desk screen shows a grey outline for them.
owner: yeah and people lend their cards to mates. the photo is how the desk volunteer can tell at the door
owner: everyone uploads a face photo and desk volunteers see it at tap-in so cards dont get lent around. staff eyes only, it isnt a social network.
agent: Okay, required on joining, and only the desk screen shows it.

## D177 (2025-08-27)
owner: somebody complained to me that the calendar opens at midnight and the laser slots are gone by one minute past, and he'd gone to bed
agent: I could shift the opening time to a decent hour, say 8am, so nobody has to stay up. It's a one-line config change.
owner: no, leave the time alone, people can sort it out
owner: the 14 day window opens at midnight and yes people do stay up for the laser. i dont care, its fair.
agent: Okay, no change from me.

## D178 (2025-08-29)
agent: Machine pages list the last three maintenance entries now. Do you want anything for scheduled checks, so they don't depend on someone remembering the notebook?
owner: the saws and sanders, anything that can take a finger off. those are the ones i worry about
owner: anything with a blade or belt gets a monthly check by a tech, logged like other maintenance. overdue checks show amber on the machine page.
agent: Okay, I'll show amber when it's overdue and log checks like the other entries.

## D179 (2025-08-29)
owner: somebody wanted to quit last week and had to email the treasurer, who was away on holiday, so it dragged on for ages
agent: I can add a leave button on the profile. Should there be a notice period, like a month, so there's time to change minds?
owner: no point, we'd lose them anyway and it's just bad feeling
owner: leaving is a button on the profile. membership runs to the end of the paid month and then the card stops. no notice period.
agent: Okay. I'll add the button and the end-of-month job.

## D180 (2025-08-29)
agent: For data requests, the chair exports the records by hand and then attaches the spreadsheet to an email. How should the file actually be sent to the person?
owner: emailing a spreadsheet of someone's details with no protection is asking for trouble, one wrong address and it's gone
owner: when we send someone their data it goes as a password protected zip and the password goes by a separate email.
agent: Okay, I'll write it up in the admin notes for the chair.

## D181 (2025-09-01)
owner: tally said 22 people in at 8am on monday and the building was completely empty, desk volunteer thought it was broken
agent: People forget to tap out and the count just accumulates. Nothing in the app clears it overnight at the moment.
owner: yeah thats on me, i never asked. what happens at the end of the day then?
owner: forgot to tap out? the system taps everyone out at closing anyway so the tally starts each morning at zero.
agent: Okay, I'll hook it to the closing time.

## D182 (2025-09-03)
agent: Hosts have been asking how to contact the people booked on their class, mostly to say bring an apron or to postpone. Should I show them the email list?
owner: no no, privacy, and one of them would end up using it for their side business
owner: hosts can message everyone booked on their class through the app. they dont get to see email addresses, replies come back through us.
agent: Okay, I'll build the in-app message and route replies through the committee mailbox.

## D183 (2025-09-04)
owner: had a row at an induction on saturday, a member wanted to argue he'd passed when the trainer said no, in front of the others
agent: Should the trainer have to give a reason when they refuse someone? I can make it a required field.
owner: short, one line. and then they come back another time, once things have calmed down
owner: if a trainer says no at an induction they write one line why, and the member can rebook after a week. no arguing at the bench.
agent: Okay, a week's wait on the rebook.

## D184 (2025-09-04)
agent: Store price list: I'm setting up the items. Are there any that should have no price at all? I've got a price on everything in the cupboard so far.
owner: we've been giving out glue and sandpaper without charging for ages, it's covered by the subs and nobody's ever argued
owner: pva, sandpaper, masking tape and blades for the scroll saw are free, covered by subs. everything else in the cupboard has a price.
agent: Okay, price zero on those, and I'll mark them as free in the list.

## D185 (2025-09-06)
owner: we have a member who goes by a different name from his legal one, and he's quite upset about seeing the old name on the calendar
agent: Currently the profile has one name field. Insurer needs the legal one on tickets, doesn't it? That's the catch.
owner: yes, it does. so two fields then, one for show and one for the paperwork
owner: display name can be whatever the member likes within reason. legal name is held separately because the insurer wants it on tickets.
agent: Okay. I'll split the profile into those two.

## D186 (2025-09-07)
agent: Committee roles can be changed by any admin at the moment, and the screen doesn't record who did it. Is that okay, or should it be stricter?
owner: no, someone promoted themselves as a joke last week and it took us a day to notice. chair only, and the log for everyone on committee to see
owner: role changes are made by the chair and every change is logged with who and when. no quiet promotions. the log is visible to the whole committee.
agent: Okay, logging each change on that basis.

## D187 (2025-09-08)
owner: the printer shelf is full of old prints nobody's claimed, there's one in there from the summer and it's a dragon
agent: I can add a collect-by date to each print. How long should people have?
owner: a couple of days after it finishes. then it can go in the box
owner: a print that finishes while its owner is out has to be collected within two days or it goes in the unclaimed box.
agent: Okay, I'll add the unclaimed box status.

## D188 (2025-09-10)
agent: Password resets are the top support email again. Four this week, mostly from people who've forgotten what they used when they joined.
owner: yeah i'm sick of it. i'm giving up on passwords altogether, they were never going to work for us, not with volunteers on the desk either
owner: ditching passwords, people forget them weekly. login is now a one-off link sent to the verified email, and that replaces the password rule from the start. link lasts fifteen minutes.
agent: Okay, I'll replace the login page and take the password fields out of the join form.

## D189 (2025-09-11)
owner: a member unsubscribed from the newsletter and then started getting it again after he rejoined. he was pretty annoyed, emailed the chair twice
agent: The rejoin resets his preferences to the defaults, which is why it came back. I can keep the old ones instead.
owner: yeah that's what i want to avoid, he'd said so clearly the first time
owner: newsletter unsubscribes are honoured instantly and never reset, even if the person lapses and comes back. nobody should have to unsubscribe from the same thing twice.
agent: Okay. I'll stop the rejoin touching that setting.

## D190 (2025-09-11)
agent: Anonymous near-miss reports: who sees them, and when? At the moment they go into the same pile as the rest and get picked up on a weekly look.
owner: that's no good, a near miss is the cheap warning before an actual injury, it shouldn't sit waiting for a weekly round-up
owner: an anonymous near miss still goes to the safety officer the same day, and it shows in the monthly count with the others.
agent: Okay, the same-day notification, and counted along with the rest.

## D191 (2025-09-13)
owner: machine pages are getting long, i saw a whole paragraph of safety text on the router page and nobody is going to stand there reading it
agent: I can put a limit on the PPE line so it forces short entries. How short?
owner: a few words, in the end that's all people take in
owner: machine pages list the ppe needed in three words or fewer. goggles, ear defenders, no gloves. long lists dont get read.
agent: Okay, I'll validate it on the tech's edit form.

## D192 (2025-09-14)
agent: The desk card reader sums up its payments every day, and right now nobody looks at the figure. It sits in the admin screen and the totals are there if you go hunting.
owner: the treasurer should get it, so she can spot gaps early, rather than at the end of the month when nobody remembers
owner: the desk card reader's daily total is emailed to the treasurer at closing. it has to match what the app says was sold.
agent: Okay, an email at closing time.

## D193 (2025-09-14)
owner: keyholder's card got turned off by the inactivity job last night, he'd been away on holiday, and there was a queue of ten outside this morning
agent: That's the six-month rule, I'd assumed it applied to every card. I can lengthen it for keyholders.
owner: no, not longer, they should be out of it altogether, it's not worth the risk of a queue
owner: keyholder cards never auto switch off for inactivity. finding out your card is dead at 7:55 with a queue behind you is not on.
agent: Okay, I'll add the exemption for that role.

## D194 (2025-09-15)
agent: Where do new library tools come from? I'm building the add-tool screen and wasn't sure whether to ask for a source or a price at that point.
owner: donations mostly, sometimes we buy a few from the small-tools pot. a tech should look at them before they go on the shelf, we had a drill with a frayed lead once
owner: new library tools are donated or bought from the small-tools budget, and a tech checks each one before it gets a barcode.
agent: Okay, I'll add a check step before the barcode is issued.

## D195 (2025-09-16)
owner: the refund approval is too strict for tiny ones, someone wanted 3 pounds back and it took a week because nobody was around to approve
agent: I can add a threshold below which the desk handles it alone. Where would you put it?
owner: ten quid. unless it's their own, obviously, we can't do that again
owner: refunds need a second approver who isnt the person being refunded and isnt whoever raised it. under ten pounds the desk can do it alone unless its their own.
agent: Okay, I'll build the threshold check.

## D196 (2025-09-17)
agent: When a junior turns 18, do they keep their ticket? I'm writing the birthday job and wanted to check what happens to the record when it fires.
owner: was going to say yes, it seems mean to make them redo it. but then the junior ticket is a different thing, isn't it, thinking about it
owner: a junior ticket turns into nothing at 18. they do the adult induction like anyone else, no automatic upgrade. growing up isnt a qualification.
agent: Okay, the junior ticket lapses on the day and nothing replaces it.

## D197 (2025-09-17)
agent: Do you want attendance numbers for classes? Bookings tell us who signed up but not who showed, and no-shows on the sewing ones look quite high.
owner: would be handy, because sewing ones keep running and i can't tell if they are worth it, the host swears they are
owner: hosts enter how many actually turned up at the end of the class, just the number. we use it to see which classes are worth repeating.
agent: Okay, a box on the host's page after the class ends.

## D198 (2025-09-18)
owner: i just noticed the refused taps are still being stored forever, they're not in the wipe. found them while looking at the database
agent: True, the job only covers the normal taps. The desk pass log sits outside it too, nothing cleans it either.
owner: the sixty day wipe also covers the refused-tap records and the desk pass log. same job, same night. one schedule to remember.
agent: Okay, I'll extend the existing job to cover both of them.

## D199 (2025-09-18)
agent: Laser stock list: now the tick box exists, I need to know what's ticked. Everything starts unticked, so the engraver form is empty right now and the first user will be confused.
owner: ive got the list in my head more or less, the techs argued about the mirror one for a good half hour on saturday
owner: acrylic, birch ply, mdf up to 6mm, card and veg tan leather are the ticked sheet stock so far. mirror acrylic is ticked but engrave from the back.
agent: Okay, I'll seed those and add a note about the mirror one.

## D200 (2025-09-19)
owner: somebody's complaining that a cancelled slot is held for the member's friends. i never said that, where did it come from?
agent: It isn't held at the moment, it just reappears in the calendar. I could add a hold if that's what's wanted, a quick one.
owner: if you cancel, the slot goes straight back on the calendar. no hidden hold for friends. whoever is quickest gets it, thats the deal.
agent: Okay, nothing to build then.

## D201 (2025-09-19)
agent: People keep dropping out of membership and we only find out when the subs stop. Do you want something sent when they go?
owner: i thought about ringing them but nobody has the time for that. email i guess
owner: a leaver gets one exit email asking why, three tick boxes and a free text line. answers go to the chair without the name attached.
agent: OK. I'll draft the exit email so it reads like a person wrote it, not a billing system.

## D202 (2025-09-20)
agent: The laser is back in service. Four people lost bookings while it was down and one of them has messaged the desk twice.
owner: ugh. my first thought was email everyone and let it be a free for all
agent: Then whoever clicks fastest wins, and the people who already lost out lose again.
owner: when a machine comes back in service the people whose bookings were dropped get first refusal on the next three days of slots.

## D203 (2025-09-21)
owner: rachel did a refresher with someone yesterday and then couldnt find the paper form to update their ticket
agent: Renewals only go through the desk at the moment. A button on the trainer page would be easy to add.
owner: trainer page: a trainer can renew any member's ticket after a refresher, and it logs who renewed whom. saves hunting for the paper form.
agent: Fine. I'll put the renew button on that page and write the log line with both names in it.

## D204 (2025-09-22)
agent: The swap request screen is working. Should the desk have a way to step in if two people disagree about a swap?
owner: i was going to say the desk approves them but thats just more queue for whoever is on
owner: slot swaps are done by both people agreeing in the app. no desk volunteer plays referee. the desk has enough to do without that.
agent: Right, so the swap just waits on the second person tapping accept. I'll drop the approve button.

## D205 (2025-09-22)
agent: Someone left yesterday with a bit of store credit still sat on their account. The code just leaves it there.
owner: honestly i dont want to send fifty pence to a bank
owner: leftover store balance is paid back to the card on leaving if its over two pounds. under that it goes in the materials pot.
owner: its the card fees mostly. they eat it
agent: Makes sense. I'll work out the leaving screen with that in mind.

## D206 (2025-09-23)
agent: Quick one while the pass layout is open, sorry, I know you're mid-shift. Here's the guest pass preview. Right now it only shows the guest's name and the date.
owner: the keyholder at the door never knows whose guest it is when someone wanders off
owner: a guest pass shows the host's name so the keyholder knows who to hold responsible for a wandering visitor. it prints on the pass sticker too.
agent: Got it. I'll pull the host's name from the pass record and lay out the sticker.

## D207 (2025-09-25)
owner: dave used a plaster from the first aid kit last week and didnt tell anyone, then the kit was empty when i needed it
agent: Should I make the kit a separate thing from the incident form so people dont feel like they're filing a report for a plaster?
owner: no, i dont want two routes
owner: using the first aid kit counts as an incident even for a plaster, so the kits get restocked. a tech checks them monthly anyway.

## D208 (2025-09-26)
agent: Lapse warnings are currently sent every week for a month, which is a lot of email.
owner: yeah people have started ignoring them
owner: i was going to say just one at thirty days but then someone lapses without a clue
owner: ticket lapse warnings go once at thirty days and once at seven. after it lapses there is one email saying how to book a re-check.
agent: Both go in the queue then, and I'll write the after-lapse email separately.

## D209 (2025-09-27)
agent: For the keyholder rota page, do you want the app to assign people to nights or just show who is on?
owner: the rota lead does it on a spreadsheet at the moment and it works. dont want to rebuild her job
owner: the keyholder rota is built a month ahead and swaps are between keyholders, the app just records who ended up doing it.
agent: OK, so the app is the record and not the scheduler. Simple.

## D210 (2025-09-27)
agent: A visitor on the website can see the full host name on public classes. A host emailed asking why her surname is on there.
owner: oh god. she is right
owner: a public class shows the host's first name only on the website. some hosts dont want to be googled. surname stays off unless they add it themselves.
agent: Easy to do. Do you want an option in the host profile for adding a surname back?
owner: lets see what the host says first

## D211 (2025-09-27)
agent: There's a payment from Tuesday with 'club sub' as the reference and no member number. It isn't matching anyone.
owner: those keep happening. treasurer will go mad if they just sit in a pile with no end
owner: payments that dont match a member number sit in an unmatched list for the treasurer. after sixty days unmatched they get sent back.
agent: I'll put them in a list on the treasurer's page and add the age on each row.

## D212 (2025-09-28)
owner: we have a drill that has been out for two months and the member is just ignoring us
agent: There's a reminder at seven days but nothing past that. I could add a hold on bookings.
owner: a loan that is fourteen days overdue gets reported to the committee and the member's bookings pause until the tool or the money shows up.
agent: Right. The committee report goes on the same overdue check as the reminder. That was a rough week for the shelf.

## D213 (2025-09-28)
agent: Tea break thought, bear with me. Parents were asking at the door again today. The event form lets anyone put a junior club on any date. Do you want it restricted?
owner: saturday is the only day we run it and the youth lead has to be there
owner: last month someone created one with nobody named and the parents turned up
owner: saturday junior club can only be put on the calendar with a youth lead named as the person running it. the form wont save otherwise.

## D214 (2025-10-02)
agent: Short one, the kettle's on. The family stuff keeps coming up at the desk this week. Parents are asking if both of them can be on the profile for their kid. At the moment it's one adult per junior.
owner: the other parent keeps phoning the desk to ask the same things
owner: a second adult can be added to a junior profile, for example the other parent. each one is asked the same questions as the first.
agent: OK. I'll add an 'add another adult' button on the junior's page.

## D215 (2025-10-02)
agent: Tickets have a few states right now: current, lapsed, expired, suspended, revoked. It's getting messy.
owner: that is too many. i never know which one means what
owner: a ticket is only ever marked current, lapsed or withdrawn, with a reason when withdrawn. the safety officer is the only one who can withdraw.
owner: and not the committee or the desk, just the safety officer. otherwise we get arguments
agent: I'll migrate the old states across into those three.

## D216 (2025-10-02)
agent: I'm halfway through adding the big machines to the list, and the router is next. The bigger cutter beside it is already in there. I'm setting up the machine list. Is the router treated like the other big machines for tickets?
owner: i wondered if it could be the one exception since only two people know it
agent: That would leave anyone able to book it with no induction.
owner: the cnc router needs its own ticket like every machine, and the first three jobs are done with a trainer watching.

## D217 (2025-10-04)
owner: got an angry email from a member who got a no-show flag when the laser was dead for the whole afternoon
agent: The no-show check only looks at whether they scanned in. It doesn't know about the machine state.
owner: a no-show isnt logged if the machine was marked out of order at any point during the slot. not their fault.
agent: I'll fix the check and clear the one flag that was wrongly given.

## D218 (2025-10-05)
agent: Writing the retention page now and about to pick the clock for the history tables. The sixty day wipe job is what I have open next to it. Quick question first. We have a retention rule for member records. Does it cover the admin action history too?
owner: no thats a different thing. the member one is about people leaving
owner: admin actions like role changes, refunds and ticket withdrawals are kept in an audit log for seven years. that one is about staff actions, not members coming and going.
agent: Right, so two separate clocks. I'll keep the log table apart from the member tables.

## D219 (2025-10-07)
agent: I just finished the stock page layout, looks tidier than before. Before I wire up anything that sends mail, one thing about the items. Stock count came up short on masking tape and nobody knew until a member asked for it.
owner: yeah we run out of stuff all the time
owner: the dust masks went last week too
owner: when a stock item falls under its reorder level the tech on stock duty gets an email. reorder levels are set per item.
agent: I'll add a reorder level field to each item in the store list.

## D220 (2025-10-09)
agent: Busy week at the desk I know. Three members have mentioned being away this month. Mark asked if he can freeze his membership while he's off for surgery. Right now he'd have to cancel and rejoin.
owner: ok yes we should allow that
owner: a member can pause for up to three months a year for travel or illness. no subs, card off, bookings cancelled. the ticket clock keeps running though.
owner: nobody has asked for a cap yet but people will push it
agent: I'll build the pause button on the profile screen.

## D221 (2025-10-11)
agent: I've got the entrance tablet running on the old tablet from the cupboard. It's a bit slow but works. Looking at it now there's way too much on the screen. The entrance tablet is showing the whole dashboard, with the booking calendar and the news feed.
owner: too much. nobody reads it
owner: the entrance tablet shows todays keyholder, the tally and any machine out of order. thats all, it isnt a noticeboard.
agent: Three things then. I'll cut the rest and make the text bigger.

## D222 (2025-10-11)
agent: I'm looking at the invoice screen with the copy link button. The wording on the pay page is still a bit stiff, I'll fix it. An invoice for the damaged jigsaw blade is still open after a month. The member says he never saw the link.
owner: i dont want to chase people forever
owner: an invoice pay link lasts thirty days. after that the person's bookings freeze until its paid, but we still dont reach into their balance.
owner: but no taking money out of their account, that's overstepping
agent: OK. The freeze is just on new bookings.

## D223 (2025-10-12)
agent: Class pages are looking decent now, the hosts have been nice about it. Hosts are asking for a CSV of who signed up for their class.
owner: yeah i can see why, they want to print a register
owner: though a spreadsheet of names with phone numbers on someones laptop for ever isnt great
owner: hosts cant export their attendee list. they see it on screen and thats enough to take a register. lists of names shouldnt be floating round in downloads.

## D224 (2025-10-14)
agent: Spent the evening poking at the mail logs, they are not pretty. Mail from the app is landing in junk for about a third of members. It's sending from a generic address.
owner: i thought it was just gmail being gmail
owner: we send from our own domain with the proper sender records so mail stops landing in junk. the tech who knows dns set it up.
agent: I'll write up the records the tech needs to add. He'll know where.

## D225 (2025-10-14)
owner: a parent told the lead something about their kid at the door and it just got forgotten
agent: There's a notes field on the junior profile but anyone with desk access can read it.
owner: safeguarding lead can add a private note to a junior profile that only they and the chair can read. parents are told such notes can exist.
agent: OK, so a separate field with its own permissions. I'll add the line about notes to the parent consent text.

## D226 (2025-10-16)
agent: Fiddling with the price list formatting tonight, the old template had far too many columns. The totals are all right, it's just the clutter. The price list has a VAT column from the template. Should I fill it in?
owner: no. were not registered
owner: prices are shown including everything. we are under the vat threshold and i am not explaining tax on a tin of danish oil.
agent: Then I'll drop the column and show a single price.

## D227 (2025-10-16)
owner: someone asked if two people can use the welding bay together to learn
agent: The bay currently allows one booking per slot. Should I let two people book it?
owner: i was going to say yes for training but the arcs are too close together I've got the bay page open if you want a picture of how it looks at the moment, but it's plain.
owner: welding bay is one person at a time. a watcher is fine if they have the ticket and a mask, but only one arc.

## D228 (2025-10-16)
agent: Dave caught me at the saw and talked at me for ten minutes about this. The table saw check is monthly like every other machine. Dave says that isn't often enough.
owner: he is right. a monthly check on a saw that gets used every day is silly
owner: the table saw's blade guard and riving knife check is weekly not monthly, and the saw locks out in the app if the check is overdue.
agent: OK. I'll change the schedule and add the lockout when it goes overdue.

## D229 (2025-10-17)
agent: The tool library page is nearly finished, the photos are the slow part. Someone asked about the chisels at the volunteer meeting. Do you want me to bill sharpening of library tools when they come back blunt?
owner: no, dull chisels are just what happens when you use them
owner: library chisels and plane irons get sharpened by the tool-library volunteer when they come back blunt. no charge, thats wear.
agent: I'll add a sharpening job to the volunteer's task list instead of a charge.

## D230 (2025-10-18)
agent: The cleaning team wants the building empty for deep clean day. Right now keyholders can still get in.
owner: they need to be able to have the day to themselves
owner: deep clean day is the one day cards dont work at all, including keyholders except the two running it. announced a month ahead like always.
owner: i thought about letting the chair in too but she'd just come and chat
agent: Fair. I'll make the two running it the only exceptions.

## D231 (2025-10-19)
agent: Still on the tool library page, the loan form is sorted. The next job is the late return side. The tool library has no late charges yet. Do you want something simple?
owner: i was going to say a flat fee but a hammer isnt a router
owner: late returns to the tool library cost two pounds a day per tool, capped at the tool's value. goes onto an invoice the same way damage does.
agent: I'll put the cap in with the invoice and use the same line item type as damage.

## D232 (2025-10-20)
owner: the bandsaw had a kickback on tuesday and then somebody used it again an hour later like nothing happened
agent: I can lock the machine in the app after an incident report is filed.
owner: after any incident with a blade machine, that machine is locked out in the app until a tech has looked at it, even if it seems fine.
agent: Right. I'll make the lock show on the booking page so people know why. Nobody was hurt, thankfully, he just looked a bit shaken.

## D233 (2025-10-21)
agent: Profile page is nearly there, just the name field left. Members can change their display name as often as they like. The desk had a case where someone changed it three times in a week.
owner: yeah that was a nightmare to follow
owner: a member can change their own display name once every thirty days. more than that and the desk cant keep track of who is who.
agent: I'll show the date of the last change in the profile.

## D234 (2025-10-25)
agent: Got the store list open to tidy up the prices column. The store price list is out of date again. Three items are cheaper than what members are paying.
owner: the tech who unpacked the delivery should just do it when the invoice comes
owner: store prices get updated when the supplier's invoice arrives, by the tech who unpacks it. old prices stay on past purchases.
agent: OK, and past purchases keep the price they were charged.

## D235 (2025-10-25)
agent: The renew button is on the trainer page and tested. Moving on to the wording around it. The trainer page has a renew button now. What counts as a refresher?
owner: we never wrote it down. it varies by machine
owner: a refresher is a short online quiz plus a fifteen minute check at the machine. the trainer picks what to watch for.
agent: I'll add a field for the trainer's note on what they watched for.

## D236 (2025-10-25)
owner: a member told me her legal name showed up on the booking calendar and she was not happy
agent: It's coming from the account record. Where else should a real name appear?
owner: legal names appear only on tickets, incident reports and invoices. everywhere else the app uses the display name. most people only know each other by first name anyway.
agent: Right. I'll swap the display name in everywhere else. I've been through a few screens already and I'll go through the rest tomorrow, so nothing is half done.

## D237 (2025-10-25)
agent: The calendar looks good with colour tags, I've been going through the yard events. There's a fire-and-forge class on the calendar for the yard. It went public without anyone looking at it.
owner: oh god. anything with sparks has to be checked
owner: anything in the yard involving flame or sparks needs the safety officer to approve the class before it goes public.
agent: I'll hold the class as a draft until the safety officer approves.

## D238 (2025-10-26)
agent: We're finishing the reminders page and I got a couple of quotes for sending texts. The cheapest one wanted a contract and a setup fee, plus a monthly minimum we'd never hit with this few members. The calendar reminder could go out by text. I priced a few providers.
owner: what do they want
agent: Around eighty a month for our volume.
owner: no text messages. email only, the sms quotes were silly money for a club this size. might look again if the club doubles.

## D239 (2025-10-28)
agent: Role screen is built and I'm testing how it behaves with the committee list. The chair tried it this morning, which is funny. Do you want the chair to be able to give roles to people?
owner: yes, thats her job. oh wait, can she give herself one?
agent: At the moment, yes.
owner: nobody can give themselves a role, not even the chair. it takes a second committee member to do it. logged like every other role change.
agent: I'll require a second committee member on every role change.

## D240 (2025-10-28)
agent: Testing the youth flag screen with some dummy people. The dates on the list are in the wrong order which I'll fix. Youth lead flags don't expire right now. Someone's check ran out in the spring and they're still showing.
owner: i found that out the hard way
owner: youth lead flag drops off by itself the day the DBS date passes its three year mark, and the person gets a heads up a month before.
agent: OK. The check date is already stored so I just need a daily job.

## D241 (2025-10-29)
agent: Machine list is nearly done, the sewing room is the last section and has a photo of the overlocker. The sewing machines are in the booking list. Do you want slots for them?
owner: nobody has ever queued for those. someone just walks in and uses one
owner: sewing machines and the overlocker dont need booking at all, just a ticket. there are six and they are never all busy.
agent: I'll leave them out of the calendar and keep the ticket check at the door.

## D242 (2025-10-31)
agent: I'm in the refund screen right now. It's got a payment method picker that I'm not sure about, and the treasurer asked about it too. For the refund screen, do you want to be able to choose where the money goes?
owner: i was going to say let the treasurer pick, then thought about the last scam email we got
owner: refunds always go back the way the money came in. card to card, bank to bank. we dont send money anywhere new on someone's say-so.
agent: OK. The screen will just show where the original payment came from.

## D243 (2025-10-31)
agent: The store page is live on the test copy. Looking at the safety kit section this afternoon. Safety kit isn't in the store list. Should it be?
owner: ear defenders and goggles hang on a hook by each machine, theyre not stock
owner: ear defenders and goggles hang by each machine and are free to use. dust masks are a store item, they are personal.
owner: people were putting their own mask in the wash. gross
agent: Right, so masks go in the store with a price.

## D244 (2025-10-31)
agent: Looking at the member profile emails today, the footer is still blank. A member's emergency contact was a number that had been disconnected for two years. We found out when it mattered.
owner: ugh. we should ask more often
owner: members get asked once a year to confirm their emergency contact is still right. one click if nothing changed. people move house and forget we exist.
agent: Fine. I'll make the email link do the confirming so it's one tap.

## D245 (2025-11-01)
agent: Class page is looking nice, the host photo crop works now. Someone said something at the desk about this. Someone booked the dovetail class last week as their first ever session and was lost.
owner: yeah the host was upset. we need to warn people
owner: classes show a difficulty tag picked by the host: beginner, some experience, or confident. saves people booking the dovetail class as their first go.
agent: Three levels, set on the class form. I'll show them as a tag on the listing.

## D246 (2025-11-01)
owner: a card turned up behind the vending machine and the desk reactivated it for someone claiming to be the owner
agent: It turned out to be a different member's card?
owner: yeah. gareth. he'd lost it I'd rather not make the desk the villain here, it was an honest mistake by whoever was on, and they felt awful about it afterwards.
owner: a found card handed in at the desk gets switched back on only after the owner shows up in person.

## D247 (2025-11-02)
agent: Reading back through the retention page I've drafted so far. It's short, which is good. The raw tap records go after sixty days, which means we lose the busiest-hours picture.
owner: oh. i do want to know about that for opening hours
owner: before the raw taps go, attendance gets rolled up into nameless totals per calendar period: heads per day, busiest hours, postcode district. totals stay forever.
agent: OK. Nothing in the totals identifies a person, so they won't hit the wipe.

## D248 (2025-11-02)
agent: Stock count checklist is on the screen now. Nothing exciting. Stock count day is the first Sunday. The offcut bin has been overflowing.
owner: whoever does the count should do the bin at the same time
owner: the offcut bin gets emptied on the first sunday with the stock count. anything smaller than a hand goes in the stove pile.
agent: Right. I'll add it to the checklist for that day. I'll leave the bin job off the dashboard and keep it as a checklist line.

## D249 (2025-11-03)
agent: Keyholder page is mostly done, I'm reading it over while the build runs. A new keyholder opened up alone on her first night and didn't know about the alarm.
owner: yeah that wasnt good
owner: new keyholders shadow two opens and two closes before they go on the rota alone, and the rota lead ticks that off.
agent: I'll add a tick for the rota lead on the keyholder's profile. Her first night was a bit of a shambles, to be fair, she handled it well.

## D250 (2025-11-04)
agent: Trainer page now shows the refresher panel. Wanted to check the quiz bit with you before I build it. What does the refresher quiz look like? I need to know what to build.
owner: i hadnt got that far. i was going to say five questions but thats too easy to guess
owner: the refresher quiz is ten questions per machine, written by that machine's trainers, and you need nine right. its open book, the point is that you read the sheet.
agent: OK. I'll put a question editor on the trainer page.

## D251 (2025-11-04)
agent: Incident close screen is done except for one dropdown. Safety officer says it's all over the shop. Incidents are free text at the moment, which makes counting them hopeless.
owner: yeah the safety officer is going mad trying to tally them
owner: every closed incident has a category picked from a list: cut, burn, eye, crush, electrical, fall, near miss, other. the safety officer picks it when closing.
agent: I'll add a dropdown on the close screen with those categories.

## D252 (2025-11-05)
agent: Out-of-order page is working. Some of the email text is a little off, I'll tweak it. A tech toggled the laser out of order and back four times yesterday and people got four emails each.
owner: i got nine, thanks
owner: emails about a machine going out of order are sent at most once per booking, however many times the tech toggles it.
agent: Got it. I'll track which bookings have already been notified. The tech apologised, he thought he was only flipping a switch on his side.

## D253 (2025-11-06)
agent: Late fee code is in and working on test data. A weird case showed up in the numbers. A drill has been marked lost but the late fee is still growing. The member's account says he owes more than the drill's worth.
owner: that cant be right
owner: late fees stop growing the day the tool is reported lost, and then it becomes a loss bill for the tool's value instead.
agent: OK. I'll make the lost button end the late fee and open the loss bill.

## D254 (2025-11-07)
owner: last club night a kid sat on the step for forty minutes and the lead didnt know who to ring
agent: The lead has the contact on their phone but nothing prompts them.
owner: a junior who isnt collected within fifteen minutes of club ending gets a phone call to the parent from the lead, and its noted on the session.
agent: I'll add a note field on the session and surface the parent's number. Poor lead was mortified, honestly. I'll keep that part friendly.

## D255 (2025-11-07)
agent: Woodshop calendar works with the one hour grid. Looks tidy but a bit lumpy for the quick machines. Woodshop slots are one hour. People are booking an hour for a single cut on the bandsaw.
owner: yeah its silly, the queue backs up
owner: the bandsaw and mitre saw are half hour slots, people only ever need one cut. the rest of the woodshop stays at an hour.
agent: I'll set that per machine so it's easy to change later.

## D256 (2025-11-08)
agent: Nightly snapshot ran fine last night, thirty seconds. I'm reading the log. Where do uploaded photos and datasheets live? The nightly snapshot only covers the data file.
owner: i hadnt thought. they cant just vanish if the disk dies
owner: uploaded files, photos and datasheets, live in a folder next to the data file and ride along in the same nightly snapshot.
agent: Fine. I'll point the snapshot at both. I'll test a restore on the spare machine this weekend.

## D257 (2025-11-10)
agent: Hardship screens are done. I was reading over how the review works. The hardship rate has no end date. Someone has been on it for two years.
owner: i dont want to make people prove they are poor every time
owner: but i also dont want it forgotten The treasurer said she dreads that job every autumn, so keep it light.
owner: a hardship rate is reviewed once a year by the treasurer with a single yes or no question to the member. no paperwork asked for.

## D258 (2025-11-10)
agent: Maintenance screen is up. Looking at the tech's last few entries, which are really short. The tech marked the lathe back in service with no note. Nobody knows what was wrong with it.
owner: i asked him and he said he fixed it
owner: a machine cant be marked back in service without a one line note saying what was fixed. 'fixed' on its own doesnt count.
agent: I'll make the note required on the button.

## D259 (2025-11-12)
agent: Class listings look good on the phone now, apart from the long ones. Some class descriptions are over a thousand words. Photos too, a host uploaded six.
owner: nobody reads past the second line
owner: class descriptions are capped at 600 characters and one photo. the long ones never got read past the second line.
agent: OK. I'll show a counter on the form. I'll keep the old long texts for now and just stop new ones going over.

## D260 (2025-11-13)
agent: Tablet screen is going well. Someone left a comment on the build about it. The entrance tablet got its language changed again.
owner: yeah some guest did it. it was welsh this time which was funny once
owner: the entrance tablet is locked to that one page. guests kept wandering into the settings. one of them changed the language to welsh, which was funny once.
agent: Right. I'll lock it with the kiosk setting so the menu bar disappears. The tablet itself is an old one, so I wouldn't count on it staying put.

## D261 (2025-11-18)
agent: Family plan page works, I'm tidying the text. Some of the older members have kids who've grown up. A parent asked what happens when her son turns 18 and he's on the family plan.
owner: i didnt think about that
owner: when a kid on a family plan turns 18 the parent gets a note and the kid can open their own account, at which point they come off the family one.
agent: OK. I'll make the email carry a link for him to start his own account.

## D262 (2025-11-20)
owner: someone took a whole roll of masking tape home and said it was free
agent: The store list marks it as free but doesn't say where.
owner: free consumables are for use in the building. taking a roll of masking tape home is how free things stop being free.
agent: I'll add a line in the store text and on the label. I'll write something short for the shelf label too, I know people don't read long signs, and the tape is cheap anyway.

## D263 (2025-11-22)
agent: Safety notice screen works. I looked at who has actually opened the last one. Urgent safety emails are getting buried. Two members said they never saw the one about the saw.
owner: email is not enough then
owner: an urgent safety notice also shows as a red banner on the next login until the person ticks that they read it. belt and braces.
agent: OK. I'll add an acknowledge tick that clears the banner. I'll write the banner text in plain words, no shouting.

## D264 (2025-11-23)
agent: Roles page is working. I'm looking at the list of volunteers against the members. A volunteer left the membership in August but still has trainer rights in the app.
owner: nobody told me
owner: a volunteer who stops being a member loses all roles the same day. the chair gets a list on the first of the month to double check.
owner: i dont trust the app to catch everything, so a list for me to check
agent: I'll generate that on the first of each month.

## D265 (2025-11-23)
agent: Print farm calendar now shows the long bookings. I sent the owner email through on the test copy. Print farm bookings are for hours, and the printer isn't connected to us. Should the app know when the print finishes?
owner: we cant see the printer
owner: print farm bookings show the estimated finish time and the app emails the owner when the booking ends, not when the print does. we cant see the printer.
agent: OK. I'll make the finish time a field the owner types in.

## D266 (2025-11-23)
agent: Damage bill screen is built. I'm tidying who gets to sign off. The tool library lets the volunteer decide damage alone. A member disputed a bill yesterday.
owner: yeah one person shouldnt be judge and jury
owner: damage is judged by the tool-library volunteer and one tech together. normal wear is never billed. if they disagree it isnt billed, simple as that.
agent: I'll add a second name to the bill form. Both of them are volunteers with day jobs, so the form needs to be quick.

## D267 (2025-11-24)
agent: Ticket page works for the three states. I'm doing the restore side now. Can a withdrawn ticket be restored with a refresher?
owner: no, if it was withdrawn something was wrong
owner: a withdrawn ticket can only be restored by a full induction, not a refresher, and the safety officer has to agree first.
agent: OK. I'll add the safety officer's sign-off on the restore screen. I'll test it with the dummy withdrawn ticket from last week.

## D268 (2025-11-24)
agent: Lockout screen is working on the test copy. I'm reading some of the tech notes. A tech cleared the planer after an incident and the notes field just says 'ok'.
owner: that tells us nothing
owner: a tech clearing a locked-out machine after an incident writes what they checked. two lines is fine, 'looks ok' isnt.
agent: I'll put a minimum on the field and a prompt. I'll show those notes on the machine page in the tech's view.

## D269 (2025-11-27)
agent: Email settings page is half done. The email list is long and a bit random. There are about a dozen emails the app sends and the committee can't see what they all are.
owner: i want a page with the lot
owner: all the automatic emails are listed on one admin page with on and off switches for the committee. safety ones have no switch.
agent: OK. I'll group them by kind with a toggle on each.

## D270 (2025-11-27)
owner: a grandad turned up to collect a kid and the lead didnt know if that was allowed
agent: The app only knows about the adults on the profile.
owner: only adults on the junior's profile can book them in or collect them from club. grandma needs adding first, takes two minutes at the desk.
agent: I'll show the allowed list on the check-in screen. The check-in screen is built already, so this is a small bit of wiring that won't take long to sort out afterwards.

## D271 (2025-11-29)
agent: Accounts screens are done, I'm going through the edit buttons. The treasurer found a payment edited in September that changed the August total.
owner: that cant happen. the accounts have to be stable
owner: the treasurer closes the books for a month by the tenth of the next. after that nothing in that month can be edited, only corrected with a new line.
agent: OK. I'll add a lock flag and a correction button. The treasurer is happy with the new layout, which is rare.

## D272 (2025-11-30)
agent: Maintenance log is working. The planer's entry has got a comment from the tech. The planer's knives need changing. The tech wants to know if the person who dinged them gets billed.
owner: god no. i dont want people hiding damage
owner: the planer's knives get changed when the tech says, and whoever nicked them on a nail gets told nicely, not billed.
agent: Right. I'll add a note field on the maintenance log for that.

## D273 (2025-12-01)
agent: Host report page is in. Looking at the numbers over the autumn. The host report from the class shows two sessions with three people in a room for twelve.
owner: that's a shame. maybe the evening is wrong
owner: a class that ran under half full twice in a row gets a nudge to the host asking if a different evening would work.
agent: I'll add the check to the nightly job. It runs once a night so the mail goes out at a sensible hour.

## D274 (2025-12-02)
agent: Desk tablet is working with the tally. The desk volunteer showed me how they use it. The tally is a number on the desk tablet. The desk volunteer says groups arrive together and they only notice once it's full.
owner: can we make it warn sooner
owner: at twenty five on the tally the desk tablet bar turns amber so the desk volunteer can warn groups arriving together.
agent: OK, I'll change the colour in the bar and leave the number alone.

## D275 (2025-12-02)
agent: Backup folder is sat at a few hundred megabytes. Looking at what's in it. The snapshot got big this month. A single photo was twenty megabytes.
owner: phones do that
owner: uploaded files are capped at ten megabytes each. phones take enormous photos and the snapshot was getting fat. the upload page shrinks pictures first where it can.
agent: OK. I'll add the resize to the upload page and a message if it's still too big. The snapshot is the nightly one that runs after midnight, so nobody is on it.

## D276 (2025-12-04)
agent: Exit form is working on the test copy. I read the replies from the last leavers. The exit form has a free text box for the reason people leave.
owner: someone wrote that they left after a near miss on the saw and nobody picked it up
owner: if someone leaves over a safety worry the chair rings them. the exit form has a tick box for exactly that.
agent: I'll add the tick and flag it for the chair.

## D277 (2025-12-05)
agent: Swap screen works between two accounts. I was testing the odd cases. Swaps work between two people now. A member asked if she could swap with a friend who has no ticket for the CNC.
owner: oh no. thats a loophole
owner: a swap cant move a slot to someone without the ticket for that machine. the app checks both ways. otherwise swapping would be a way round inductions.
agent: OK. I'll run the check when the second person accepts.

## D278 (2025-12-05)
agent: Sheet stock rack is on the list. I'm looking at the label sheet design. The sheet stock list has codes but the rack has no labels. People are guessing at prices.
owner: i was going to put the prices on a board but then someone moves it
owner: sheet stock is stored flat on the rack by thickness and each sheet carries a price label with the stock code printed on it.
agent: I'll set up the label printing for the stock codes.

## D279 (2025-12-07)
owner: closing up last night nobody had turned off extraction and it ran all night
agent: Keyholders have a paper list at the moment.
owner: keyholders get a one page closing checklist in the app: tally at zero, sockets, extraction off, back door, lights. tick and done.
agent: Fine. I'll put it on the keyholder's home screen. It's tea time here and I'm off for ten minutes, back soon. I'll make the list printable too, someone will want it on the wall by the door anyway, I expect.

## D280 (2025-12-08)
agent: Bill screen for lost tools is built. Someone mentioned a case at the desk. A member lost a router and the bill is more than he can pay. He's been in tears at the desk.
owner: oh no. we shouldn't make a hardship case out of it
owner: the committee can write off a lost-tool bill if they think its fair, recorded in the audit log with two names.
agent: I'll add the write-off button on the committee's bill page.

## D281 (2025-12-09)
agent: Profile page is working and I'm trying it as a normal member. The profile page has tabs for tickets, bookings and invoices. People say they can't find their balance.
owner: its too fiddly
owner: profile shows the member their own tickets with lapse dates, their bookings, balance and invoices. one page, no tabs. thats the page people actually land on after login.
agent: OK. I'll merge them into one scroll. Someone at the desk said the page looked busy yesterday, so I looked at it again.

## D282 (2025-12-10)
agent: Calendar slot lengths work per machine now. Looking at the woodshop list again. The lathe slots are an hour like the rest of the woodshop. Someone was rushing a bowl last week.
owner: yeah i saw. not good
owner: the lathe is ninety minute slots because nobody finishes a bowl in an hour and rushing a lathe is how accidents happen.
agent: I'll set the slot length for that machine only. I'll leave the rest of the grid as it is for now and see how it looks on a phone.

## D283 (2025-12-10)
agent: Store list has the price history column now. A few members grumbled about the change. The mdf price went up a lot this week and members noticed at the till.
owner: they were annoyed. a bit of warning would be nice
owner: not for every small change though The cupboard is looking better stocked lately, so nobody's moaning about empty shelves.
owner: a price change over twenty percent on any store item gets a line in the newsletter so nobody feels ambushed at the cupboard.

## D284 (2025-12-12)
agent: Event page has the host box now. Someone phoned the desk about a class. The host of Saturday's class has gone off sick. Right now someone has to delete and recreate the event.
owner: that loses all the sign-ups
owner: if a host drops out another trainer can take the event over with one click from the event page. the picker only lists people allowed to run that kind of event.
agent: OK. I'll add the button on the event page. I tested it on the old Saturday class and it needed a second pass.

## D285 (2025-12-12)
agent: Card list page is done. The photo check at the desk is working fine. The desk has a photo check but no rule about people lending cards.
owner: someone borrowed his brother's last week and got in
owner: cards are personal. lending yours gets one warning and then the committee decides. the photo check at the desk is how we notice.
agent: I'll add a note field on the card record. I'll keep any wording about it gentle in the committee page.

## D286 (2025-12-12)
agent: Dashboard has the incident count in. I'm tidying the chart. The incident list is long but the committee only wants the trend.
owner: yeah, i dont want them poring over details
owner: the committee dashboard shows incidents per month by category for the last two years. numbers only, no names, no machine ids under five incidents.
agent: I'll add the monthly chart to the dashboard. The committee asked for it in the last meeting, I just wanted to check the shape of it.

## D287 (2025-12-13)
agent: Email routing page is done. A few committee members complained. The treasurer's emails about unmatched payments are also going to the whole committee.
owner: they hate that
owner: emails to the committee about money, refunds waiting or unmatched payments, go to the treasurer only. the rest of the committee didnt want them.
agent: OK. I'll route the money ones through the treasurer's address. I'll test it with the real inbox settings once the treasurer is online. Fair enough, they're busy people.

## D288 (2025-12-13)
agent: Loss bill screen is working. Looking at a case from last month. A drill marked lost turned up in the back of someone's van. The loss bill was already issued.
owner: oh good, so cancel it
owner: a tool reported lost that turns up later gets the loss bill cancelled, or refunded the way it was paid if already settled.
agent: I'll add a found button on the loss bill. I'll make the wording of the note kind, it's a nice story anyway.

## D289 (2025-12-14)
agent: Roles page shows last login dates now. Some of the dates look old. A technician hasn't logged in for four months.
owner: she might have left. i dont want to just take her off though
owner: trainers and techs who havent logged in for ninety days get a 'still with us?' email from the chair. no automatic removal.
agent: OK. I'll set the job to email the chair a list. I'll write the email so it sounds friendly and not like a robot.

## D290 (2025-12-14)
agent: Quiz tables are in place. I was looking at what gets stored. The quiz stores every answer at the moment. Do we need to keep them?
owner: no. thats a lot of data about nothing
owner: quiz answers arent kept, only pass or fail and the date. nobody needs to know which question you got wrong in 2025.
agent: I'll drop the answer table and keep a result row. I'll keep the date column as it is, the existing screens only use that.

## D291 (2025-12-15)
agent: Machine page layout is done. I'm looking at the table saw entry. A full sheet on the table saw was nearly dropped last week because there was only one person.
owner: yeah dave said. you cant do that solo
owner: machines have a 'needs two people' flag for anything where an extra pair of hands is a safety thing, like full sheets on the table saw. the booking page says so.
agent: OK. I'll add the flag on the machine page. I'll go through the other machines with Dave later this week to see which ones get it.

## D292 (2025-12-16)
agent: Unmatched list page is working. The treasurer sent me a few examples. A payment came in from 'J Smith' and the treasurer can't tell which J Smith it is.
owner: usually its someone who forgot the number
owner: the treasurer can attach an unmatched payment to a member by hand, and it logs who did it. usually its someone who typed their name instead of the number.
agent: I'll add a match button on the unmatched list. I'll keep the list sorted by date so the old ones don't hide.

## D293 (2025-12-17)
agent: Class form is nearly finished. I'm doing the sign-up checks next. The class form has no way to say whether a ticket is needed.
owner: the router class had three people who had never been inducted
owner: classes that need a ticket say so, and the app wont give a seat to someone without it. intro classes need none.
agent: OK. I'll check at sign-up and show the rule on the listing. I tried it with a dummy class and it looked fine on a phone.

## D294 (2025-12-17)
owner: the lead had to ring a parent about an allergy at the last minute and couldnt find it
agent: The notes are in the profile but you have to open each kid.
owner: junior club leads get the kids' emergency contacts and any allergy note for that session on their phone, and it disappears from their view at midnight.
agent: I'll build a session view for the lead's phone. I'll test it on my own phone tonight, which has a cracked screen but works, so a decent worst case for the app.

## D295 (2025-12-18)
agent: Admin search is working but only on the number. People keep asking. The admin search only finds people by member number at the moment.
owner: the desk keeps getting asked by name
owner: search in the admin area finds members by display name, legal name or member number. not by address or date of birth.
agent: OK. I'll add the other two fields. I'll check it with some awkward names, like the two Davids. Fair, I can see why the desk wants that.

## D296 (2025-12-18)
agent: Keyholder home screen is looking good. I was thinking about what goes on it. Keyholders are phoning the desk to ask how many are in the building.
owner: they should just see it themselves
owner: keyholders can see the live tally number on their phone when logged in. just the number, the same as the desk bar.
agent: I'll add a number to their home screen. I'll check the page loads fine on an old phone as well.

## D297 (2025-12-19)
agent: Booking calendar is working for the evening hours. I'm looking at the closing times. Someone booked the laser for ten to ten last night and was then chased out when it closed.
owner: that was silly
owner: a booking cant start within the last thirty minutes before closing on any machine. you would only be setting up to stop.
agent: OK. I'll block those slots in the calendar. I tested the calendar with the closing times we have at the moment and it looks fine.

## D298 (2025-12-20)
agent: Access page is working. The card reader on the cupboard has been playing up. The store cupboard has a card reader on it. It keeps failing.
owner: i thought about a camera but i hate that
owner: the store cupboard is unlocked by a tech or the desk volunteer, not by member cards. it was that or a camera.
agent: Right. I'll remove the reader from the access setup. Nobody has complained about the tech and desk volunteer being the ones to open it, so far.

## D299 (2025-12-22)
agent: Account screens work for the turning-18 case. I'm testing with a dummy family. A member turned 18 and wants to move off the family plan. Does he get his old tickets?
owner: his history yes, he did the junior inductions and we dont want that lost
owner: an 18 year old opening their own account off a family plan keeps their member history but starts with zero adult tickets.
agent: OK. I'll carry the history across and reset the tickets.

## D300 (2025-12-24)
agent: Newsletter page is done. I'm looking at what goes in the safety box. The newsletter has a space for safety news and nobody fills it.
owner: the safety officer should do it
owner: once a quarter the safety officer writes three lines for the newsletter about what went wrong and what changed. no names, no dates.
agent: OK. I'll add the reminder to her task list. I'll write the reminder text to be short and friendly, not a nag.

## D301 (2025-12-25)
agent: The insurer's form asks when each member last used a machine. I can work that out, but the privacy notice says nothing about it yet. Do you want me to draft a line for it? The wording is the part I'd get wrong.
owner: hm, i was going to say just dont store it. but they do need it for the renewal
agent: Right, and the ticket already has room for a date.
owner: privacy notice updated: we do hold the date someone last used each machine, stored on the ticket, because the insurer needs it. the promise about door comings and goings is unchanged.
agent: Got it. I'll write that into the notice text and leave the door paragraph alone.

## D302 (2025-12-27)
owner: just tried the rota lead account on my phone, it opens the keyholder list fine. nice
agent: Yes, availability shows. It also shows the members' profile links in that list, which looked like a leftover from copying the admin view.
owner: ugh yeah that cant stay
owner: the rota lead role can see keyholder availability and nothing else about them. it isnt a back door into member data.
agent: Okay, I'll strip the profile links and test it with a fresh account.

## D303 (2025-12-27)
agent: The mail provider had that hour-long outage yesterday and 40 emails just failed in the log. Right now a failed send is lost. Retrying is easy, but I need to know how long to keep trying.
owner: oh god, first thought was retry forever. but a booking reminder from three days ago is just noise
agent: True, nobody wants a stale reminder.
owner: if the mail provider is down, emails queue and go when its back. anything older than a day when it comes back is dropped except safety notices.
agent: Fine. I'll leave the safety notices as the one thing that always goes, however late.

## D304 (2025-12-28)
owner: had two people swear the bandsaw was cutting badly, turned out the resaw blade was on and nobody knew
agent: The machine page only shows the name and the ticket requirement at the moment. A blade field is a small addition.
owner: yeah. we only have the two blades, fine and resaw
owner: the bandsaw has two blades, the fine one and the resaw one, and the machine page says which is on. only techs change it.
agent: Okay, I'll add the field to the machine page with those two options.

## D305 (2025-12-29)
agent: Right now a host cancelling a class just sends the standard 'class cancelled' email. The cancel button doesn't ask for anything. Should I add a box?
owner: i wanted to say optional text box. then thought about the woodturning night that got dropped with no word and everyone was cross
agent: That was the one where six people turned up, I think.
owner: a host who cancels gets asked for a reason, shown to the people booked. 'ill' is fine. silence isnt. people deserve to know why their evening changed.
agent: Understood. The cancel button will stay disabled until the box has something in it.

## D306 (2026-01-01)
owner: three people have asked me in the last week if we can get a japanese pull saw for the library. i keep a list in my notes app and it is a mess
agent: I could add a simple list inside the app, tied to the member who suggested each tool.
owner: yes, a page for it. just keep it simple
owner: the library has a wish list page where members suggest tools. the volunteer buys from it when the budget allows, cheapest sensible one.
agent: Sounds good, I'll start with a form and a list view for the volunteer.

## D307 (2026-01-04)
agent: I had a first draft of the finance pack with a table for every income stream and a category breakdown. It runs to six pages.
owner: no way, the treasurer will cry and nobody will read page two
agent: What would you cut it to?
owner: the agm finance pack is three numbers per month: subs in, store in, costs out. plus one chart. nobody reads more than that.
agent: Done. I'll rebuild it around those three and build the one chart.

## D308 (2026-01-05)
owner: had a lad at the tuesday induction who just watched because his hands were bandaged. trainer didnt know what to tick in the app
agent: Today the options are passed or not passed, so the trainer probably left it blank.
owner: yeah. wants a third option
owner: an induction can be recorded as 'observed only' when the member watched but didnt get hands on. that isnt a ticket and doesnt start any clock.
agent: Okay. I'll add it as a third outcome, labelled to match.

## D309 (2026-01-05)
agent: The door list in the install notes has the back door as 'TBD' for the reader. Is it getting one?
owner: no way. its the fire exit, i was about to take the tbd out. people keep cutting through to the bins and propping it
agent: Ah, that's the propping problem.
owner: the back door is a fire exit only. it has no reader, and opening it sounds the local buzzer so people stop using it as a shortcut to the bins.
agent: I'll remove it from the entrance list and drop a note in the install notes.

## D310 (2026-01-07)
owner: a member wants to do a 6 hour cnc run for her sign for the fete. the max is 3
agent: Right now the booking form rejects anything over the machine's max, so she can't even submit it.
owner: dont want to just lift the max. but one-offs happen, so she should be able to ask somebody
owner: a slot longer than the machine's usual max can be asked for from a tech, for one-off big jobs. they say yes or no in the app.
agent: Okay, I'll add a request button on the over-length message and send it to the machine's techs.

## D311 (2026-01-08)
agent: The consumables cupboard scan failed for the third time today. People walked off with sandpaper unrecorded.
owner: its the scanner, not them. but i dont want to put a camera on it either
agent: A camera isn't needed if someone's standing right there.
owner: whoever unlocks the cupboard watches the scan happen. not because we dont trust people, because the scanner is fiddly. they stay until the purchase shows on the tablet.
agent: Okay. I'll add a line to the unlock screen to say so.

## D312 (2026-01-08)
owner: spent my sunday emailing invoices to two people for their expenses again. so dull It's been a long weekend of copy and paste.
agent: The invoices already exist as pages in the app. A pdf render is a small job.
owner: good, then they can do it themselves
owner: members can download their invoices as pdfs from the profile. two people needed them for expenses and i was emailing them by hand.
agent: I'll put a download link next to each invoice on the profile.

## D313 (2026-01-11)
agent: Currently the incident form is filled in by whoever's hurt, or a bystander. During the pottery class last week nobody did.
owner: right, the person with a cut finger just wants to go home. i was going to leave it to the injured person but no
agent: The host is in the room anyway.
owner: incidents that happen in a class are logged by the host, not left to the injured person, and the host gets a reminder next morning if they havent.
agent: Alright, I'll build that: the host logs it, and a reminder email goes the next morning.

## D314 (2026-01-11)
owner: provider emailed me a polite warning about api use. what are we doing to them?
agent: Every send calls their bounce endpoint to check the address first. That's a request per email, so a big announcement is hundreds.
owner: ok stop that
owner: bounced-mail checks run nightly from the provider's report, not on every send. it was hammering their api. a day's delay in noticing a dead address is fine.
agent: I'll move it to a nightly job that reads their report.

## D315 (2026-01-11)
agent: The laser page has a chiller temperature field now, but there's no sensor, so somebody has to type the number in. Who?
owner: theres a display by the laser room door, i checked this morning, shows it clear as day
agent: So the number comes from there.
owner: the laser's chiller temperature is on a little display by the door of the laser room and the first booker of the day notes it in the app.
agent: Okay. I'll show that prompt on the first laser booking of each day.

## D316 (2026-01-12)
owner: a member said she thought she'd imagined booking the dyeing class, it just disappeared from the list
agent: That's what the cancel does now: the listing is removed immediately, and only the email tells you.
owner: i did think about leaving them up forever. thatll clog the page
owner: a cancelled class stays visible, struck through, for a week. vanishing listings made people think they imagined booking. after that it goes from the list.
agent: Okay, I'll add the strikethrough style and a cleanup that runs nightly.

## D317 (2026-01-14)
agent: The roles page lists the nine role names with no explanation. Do you want me to write the descriptions myself?
owner: no, they'd be wrong. the techs know what a tech does, i dont
agent: So the holder should write it.
owner: every role has a one paragraph description in the app, written by whoever holds it now. new volunteers kept asking what a tech actually does.
agent: I'll make it an editable field on the role, visible on the volunteers page.

## D318 (2026-01-14)
owner: someone left in 2022 and the treasurer wants to hand their old number to a new joiner because the numbers are running up. thought that was reasonable for a second
agent: The bank reference is the number, so payments from the old member's standing order would land on the new one.
owner: oh yeah. nope
owner: member numbers are never reused, even after someone is long gone. the bank reference would get confused. a number belongs to one person for good.
agent: I'll leave the counter as is and never recycle.

## D319 (2026-01-17)
owner: the profile page for the old regulars is huge, 300 rows of store purchases. scrolling on a phone is a joke
agent: I can cap it at the last fifty rows.
owner: no, they need to see the money trail, thats the point. but older stuff can fold up
owner: store purchases and top-ups show on the member's profile for two years, older ones roll into a yearly total. keeps the page short without losing the money trail.
agent: Right. I'll build the yearly total rows from existing data, so nothing needs migrating.

## D320 (2026-01-18)
agent: The library page shows 'out' for the planer thicknesser but you can't do anything with that. People are phoning the desk. Also, it's the third time this month somebody has rung the desk asking if a tool is back. Tuesday was busy.
owner: a queue would help. email when its back
owner: members can put their name down for a library tool thats out and get an email when it comes back. first in the queue has two days.
agent: I'll build the queue and a two day hold when the tool returns.

## D321 (2026-01-19)
owner: went through the join page on my phone at the pub. gave up half way down, so would a new person
agent: It's one long form now: details, plan choice and card payment on the same page.
owner: split it up
owner: the join flow is three screens, details, plan and pay, with a progress bar. people abandoned the old single long page halfway down.
agent: I'll put the plan comparison on the second screen so the price is visible before the card.

## D322 (2026-01-20)
agent: The funder wants a visitor report. I can run it from the raw door log, or from the monthly totals we keep after the raw log is trimmed.
owner: the totals. they said quarterly, which is a pain but fine
owner: funder report is generated from the rolled-up totals: unique visitors per month and postcode districts, one page pdf. they asked for it quarterly.
agent: Okay. I'll format it to fit one page for their template.

## D323 (2026-01-21)
owner: trainers keep saying inductions never get a slot because members grab all the machine time three weeks out
agent: The trainer booking uses the same window as members, so they're all competing for the same days.
owner: give trainers a bit more runway
owner: trainers can block a machine for an induction up to 21 days ahead, a week further than members can book. otherwise inductions never found a slot.
agent: Alright, I'll change the trainer block date limit and leave the member one alone.

## D324 (2026-01-23)
agent: I was adding argon to the store list. It's priced per litre, so we'd need a way to log the cylinder usage.
owner: oh no, dont make it a store item. people booking the welding bay shouldnt have to scan gas
agent: So it's just built into the bay price.
owner: argon isnt a store item. welding gas is included in a welding bay booking and the tech swaps the bottles.
agent: Fine, I'll take it off the store list.

## D325 (2026-01-24)
owner: extraction engineer is coming thursday, no idea how he gets in. he isnt a member
agent: The desk pass covers visitors, so he could get one. But a contractor is not quite a visitor.
owner: same pass. visitor rules apply, just no wandering about alone
owner: contractors, like the electrician or the extraction engineer, get a desk pass like any visitor and the keyholder walks them round.
agent: Okay. I'll check the pass form copes with a company name.

## D326 (2026-01-25)
agent: A parent emailed asking if the knife-making class is okay for a fourteen year old. The listing doesn't say anything about age.
owner: i could just say adults only on those ones. but the pottery one is fine for kids
agent: It varies by class, so the host should say.
owner: classes can have a minimum age set by the host, and the app shows it on the listing. sixteen is the default.
agent: Okay, I'll add the age field to the class form, prefilled with that number.

## D327 (2026-01-25)
owner: a guest dropped a clamp on their foot last night, the member who brought them filled in the form and put the guest as the only name
agent: The report has a person involved and a reporter, with no field for who's responsible.
owner: the guest isnt a member, so someone has to be on the hook
owner: if an incident involves a guest the member who brought them is named on the report as host. goes with being responsible for them.
agent: I'll add that as a labelled line on the report, filled in from the desk pass.

## D328 (2026-01-28)
agent: The committee wants a weekly email. I started with a full report: membership graphs, bookings, income, everything. Sorry, I got carried away with the charts again, they were pretty though.
owner: nobody opens those. five lines, that's all they have time for
agent: Which five?
owner: the weekly committee summary email is five lines: new members, leavers, open incidents count, machines out, money waiting. sunday evening.
agent: Okay, I'll keep the template plain text so it reads fine on a phone.

## D329 (2026-01-28)
owner: a new desk volunteer was on the rota her first night and didnt know how to open the till. awkward
agent: Right now anyone with the role can go on the rota straight away.
owner: she should have shadowed someone first, one hour is enough
owner: desk volunteers do a one hour shadow shift before going solo and the app wont put them on the rota until its ticked.
agent: I'll add the tick box to the volunteer record.

## D330 (2026-01-30)
agent: Someone tried to check out a router at seven last night with nobody at the desk. I can't see how the app knows whether anyone's in.
owner: it doesnt need to guess, the desk volunteer signs in on the tablet anyway
agent: So I can use that to decide.
owner: the library is open for checkouts only while a desk volunteer is in, shown as green on the library page.
agent: Fine, I'll add the green or grey status at the top of the library page.

## D331 (2026-01-31)
owner: somebody wanted to give us fifty quid and there was nowhere on the site to do it. i said just pay a sub, which is rubbish
agent: A donation can't be a subscription, but I can wire a one-off payment button to the same processor.
owner: yes, and it mustnt get mixed into subs when the treasurer does the books
owner: donations get their own button on the website with any amount, and they are kept apart from subs in the books.
agent: Okay, I'll tag donations as a separate payment type.

## D332 (2026-01-31)
agent: Profile ticket list is built. I put machine, date, lapse date and the trainer's name in each row. It's crowded on mobile.
owner: trainer name isnt something a member needs to see every time. keep it in the record though, for the insurer
owner: the ticket list on a member's profile shows the machine, the date and the lapse date. trainer names are in the record but not on that screen.
agent: Done, that gives the row more room for the date.

## D333 (2026-01-31)
owner: the manual pdfs are going unread. i watched someone walk up to the lathe and ask the person next to them how to use it
agent: The machine page links to a pdf, and nothing else. A video would work better for most people.
owner: yeah, trainers can film it on a phone. keep it short or nobody sticks around
owner: each machine page has a short video made by its trainers, two minutes max. people watch a video who would never open the manual.
agent: Good, I'll add an upload slot and a player to the machine page.

## D334 (2026-01-31)
agent: The weekly numbers show 214 members and four of them are named 'tech test' or similar. The membership figure is off by those.
owner: annoying. the techs make them to try the flows
agent: I could filter on the name, but the clean way is to remove the accounts.
owner: test accounts made by the techs are named test-something and get wiped every sunday night so they dont pollute the numbers.
agent: Right, I'll add a job that deletes anything with that prefix.

## D335 (2026-02-01)
owner: a mum asked how to see if her daughter is booked on saturday club. she was digging through emails
agent: The junior bookings are on the child record, but only admins can open it.
owner: parents should see their own. but the kid's name is not for anyone else to see
owner: parents can see their own kid's club bookings on their account page. thats the only place a junior's full name appears outside admin.
agent: I'll add a section on the parent's account page, listing only their own children.

## D336 (2026-02-02)
agent: I'm drawing up the door list for the installer. For the yard gate, do we need a reader? Not that I'm in a hurry, the installer isn't due until next week anyway, but I'd like to send him one tidy page.
owner: no, its a gate with a padlock. the keyholder lets the delivery lads in
agent: So there's nothing for the app to do there.
owner: the yard gate has a padlock and the keyholder opens it for deliveries. no reader, no cards, it isnt an entrance.
agent: Okay, I'll leave it off the list.

## D337 (2026-02-02)
owner: one member is on the waiting list for like nine slots. that cant be fair and the list is long for the cnc
agent: The waiting list has no limit. When a slot opens, it emails the first person.
owner: limit it, say two. and give them an hour to grab it
owner: a member can be on the waiting list for at most two machine slots at a time. the list emails the first person and gives them an hour.
agent: Okay, I'll add the limit check when someone joins a list.

## D338 (2026-02-02)
agent: The strike count for no-shows goes up and never down. Someone's at four from last year. Fair warning, the code that counts them is a bit tangled, so I'm reading it again before touching anything.
owner: i was going to say after six months. nah, simpler to reset them monthly
agent: And broken machines?
owner: no-show strikes wipe on the first of each month and a tech can remove one if the machine was actually broken. the week ban stays.
agent: Got it, I'll leave the ban length alone.

## D339 (2026-02-04)
owner: we keep losing drill bits from the little drawer, nobody pays for them I counted the little bags this morning and the numbers don't match what I'd expect from the drawer.
agent: It's an honesty box at the moment, so there's no record.
owner: just run it like the store. i dont want a second system
owner: the vending drawer for drill bits and jigsaw blades is priced per piece and works like the rest of the store, scan and it comes off your balance.
agent: Right, I'll put each item in the store list with its own price.

## D340 (2026-02-08)
agent: Hosts keep asking what members would like to learn. At the moment, they ask in the chat group.
owner: a page where people can ask for a class is better than scrolling the group. and a thumbs up so we can see demand
owner: members can ask for a class we dont run yet on a requests page, and others can add a thumbs up. hosts look there for ideas.
agent: Okay, I'll build it so the hosts see the most popular ones first.

## D341 (2026-02-10)
owner: a member moved to the cheaper plan on the 19th and now there is a refund sum nobody can work out
agent: It currently prorates by day. That's where the odd amounts come from.
owner: scrap the sums. keep it simple for the treasurer
owner: plan changes take effect from the next first of the month. no mid-month sums. ask before the last day of the month and its done for the first.
agent: Understood, I'll change the confirmation screen to say the date it applies from.

## D342 (2026-02-12)
agent: The incident form needs a login. Last week a visitor cut a hand and the desk volunteer couldn't file it because the visitor had no account.
owner: right, the person helping might not even be a member. let them do it from the tablet
owner: the incident form works without logging in from the desk tablet, for when the person helping isnt a member. the desk volunteer's name is attached.
agent: Okay, I'll make the form open on the desk tablet.

## D343 (2026-02-14)
owner: got a booking reminder at 2am last night. the member isnt happy, neither am i
agent: That was a reminder for a seven o'clock slot. The scheduler just runs when it's due.
owner: people are asleep at that time
owner: quiet hours for email: nothing automatic is sent between ten at night and seven in the morning except safety notices.
agent: I'll look at how the scheduler picks what to send in that window.

## D344 (2026-02-16)
agent: The safety officer saw a loose guard on the table saw on Friday evening and had to ring a tech to lock it out. Only techs have that button.
owner: silly. the safety officer should be able to as well, from their phone
agent: And bringing it back?
owner: the safety officer can now also lock any machine out from their phone with a reason, on top of the techs. only a tech can bring it back.
agent: Okay, I'll add the lockout button and a reason box for their role.

## D345 (2026-02-17)
owner: someone asked what a spokeshave was at the desk three times this week The two I tried to describe from memory were pretty embarrassing, I'm no woodworker, so I'd rather not guess at them.
agent: The library pages have just the name and a status for now.
owner: photo, what it's for, and a tip. that's it
owner: every library tool page shows a photo, what its for and one tip. half the borrowing questions were 'what is a spokeshave'.
agent: Nice, I'll add those as fields the library volunteer fills in.

## D346 (2026-02-17)
agent: A member two months behind booked a class last night, and the app let them. We never said what arrears should block.
owner: they shouldnt book. but i dont want to lock people out of the building, hand tools are fine
agent: Until when?
owner: a member in arrears cant book classes or machines but can still come in and use hand tools until the twentieth cutoff.
agent: Okay, I'll add the check to both booking screens.

## D347 (2026-02-18)
owner: a woman joined with a woodshop ticket from another makerspace and asked if she can skip our induction
agent: I can add a field to record outside tickets.
owner: no, we cant vouch for their paperwork. she does ours, but the trainer can go quick if she knows her stuff
owner: someone with tickets from another makerspace still does our induction, but the trainer can keep it short. we dont import other people's paperwork.
agent: Okay, I'll leave the induction flow as it is, then.

## D348 (2026-02-19)
agent: Dust everywhere in the woodshop yesterday. Somebody ran the planer with the extractor off. I checked the wiring diagram you sent last month and it looks reachable from the cabinet.
owner: can the readers know? i dont want to rely on a sign
agent: The extractor has a current sensor I could hook into the reader's wiring.
owner: the dust extractor has to be switched on at the wall before any woodshop reader will start a session. the reader checks a little current sensor.
agent: Good, I'll write the reader check that way.

## D349 (2026-02-20)
owner: committee asked how many people can use the laser. i said i dunno, i was going to count by hand
agent: A name list would be easy to build, but it exposes more than they need.
owner: right, just the number
owner: the committee can see how many members hold each ticket, as a count. not who. useful for deciding which inductions to run more of.
agent: Okay, I'll add a count per ticket on the committee dashboard.

## D350 (2026-02-20)
agent: The desk pass form has a phone number field I copied from the member form. Do visitors fill it in? The pass is printed from the tablet and the layout looked fine, just fuller than I expected.
owner: oh, take it out. it should be name and who they're here to see and thats it
owner: a desk pass needs a name and who they are visiting, nothing else. we dont ask visitors for an address or a phone.
agent: Okay, I'll delete the extra fields from the pass form.

## D351 (2026-02-21)
owner: opened the calendar on my phone to check the laser and had to pinch and scroll sideways for a week of columns. useless
agent: The week view is wide because it shows every room at once. The day view is much narrower.
owner: ok, the first thing people see should be a few days only. keep the week one for the laptop crowd
owner: the calendar's default view is today plus two days, per room. the week view exists but it was unreadable on a phone.
agent: Alright, I'll rework the landing state and leave the week layout as is.

## D352 (2026-02-21)
agent: The store list has an item called 'steel offcuts'. Are those sold by weight?
owner: no, offcuts go in the tub by the welding bay and anyone takes what they like. only proper new steel is sold, by the metre
agent: That's two different things then.
owner: scrap metal from the welding bay goes in the skip tub and is free to take. new steel is a store item sold by the metre.
agent: I'll rename the store entry and remove the offcut one.

## D353 (2026-02-23)
owner: the dovetail class listing just says 'learn joinery'. three people signed up, the spoon carving one next to it is full
agent: The listing form has a description box but no required fields beyond the title and time.
owner: people want to know what they leave with. 'skills' is allowed but a spoon fills seats faster
owner: a class listing has to say what people take home at the end. 'skills' is allowed but a spoon fills seats faster.
agent: Okay, I'll add that as a required field on the form.

## D354 (2026-02-25)
agent: Plan changes now go through the plan screen. What happens when a hardship member wants to move up to standard, or back?
owner: i dont want the desk fielding those. its money and privacy, the treasurer should do it
agent: So the self-service screen shouldn't offer it.
owner: a hardship member moving to standard or back is handled by the treasurer by hand, not through the plan screen. keeps it off the desk.
agent: I'll hide the option from hardship members and give the treasurer an edit screen.

## D355 (2026-02-26)
owner: keyholder asked me what you do if an ambulance gets called. nothing in the app for it, we just remembered to send an email
agent: An email could sit unread for an hour, which is the opposite of what's needed.
owner: yeah, ring the chair. they should be able to find the number at the time
owner: if an ambulance is called the chair gets a phone call from the keyholder straight away, not an email. the app shows the chair's number to keyholders for that.
agent: Okay, I'll add the number to the keyholder view.

## D356 (2026-02-27)
agent: The closing reminder text currently says 'Dave, you are still tapped in'. It goes out one by one to each person.
owner: feels like telling off. one message to everyone there, no names, just a nudge
agent: Same time as now?
owner: the closing nag names nobody. it goes to everyone tapped in at quarter to and says fifteen minutes, finish up.
agent: Okay, I'll rewrite the message and send it as one batch.

## D357 (2026-02-27)
owner: techs keep missing that the bandsaw check is overdue, they only see it when they walk past I just read the log and four checks were already a week late on Friday, which is what started me on this.
agent: There's an overdue list on the tech page, but nobody opens it.
owner: push it to them. monday morning, single email
owner: techs get a monday email of every machine with an overdue check or open fault. one list, most urgent first.
agent: Understood, I'll build the list from checks and faults together.

## D358 (2026-02-28)
agent: The returns screen takes a photo of the tool. I wondered who looks at them.
owner: mostly nobody until the planer came back rusty and the borrower said it was fine when she took it
agent: So the photo is the proof.
owner: a tool that comes back wet or rusty is a damage conversation. the photo at return is what settles it.
agent: I'll make sure the photos are kept with the loan record.

## D359 (2026-03-01)
owner: treasurer wanted to know who's behind. she doesnt want people getting emails she hasnt looked at first
agent: I had the system sending a warning at two months, then a restriction.
owner: take that out. just give her a list on the first and let her judge each one
owner: the treasurer gets a list on the first of who has gone two months without paying, and decides person by person. nothing automatic happens at that point.
agent: Okay, I'll remove the automatic steps and build the list.

## D360 (2026-03-01)
agent: The reader lights: green is go and red is no. Do you want a fixed set of two?
owner: a member suggested a warning colour for when the ticket is about to lapse. think it's a lovely idea
agent: Amber would show for the last month.
owner: a machine's reader shows green for go, amber for ticket lapsing within a month, red for no. the amber was a member's idea and its lovely.
agent: Good, I'll update the reader firmware logic and the colour legend on the door.

## D361 (2026-03-02)
owner: people keep asking me who knows arduino. i just point at whoever i remember
agent: There's no free-text field on the profile at the moment. I could add one.
owner: a short line, ask me about dovetails or whatever. and blank until they fill it in themselves, some will hate it
owner: members can add a short 'ask me about' line to their profile, like dovetails or arduino, visible to other members. opt in, blank by default.
agent: Okay, I'll add the field with a short length limit.

## D362 (2026-03-03)
agent: A tech booked the router for a member who couldn't use the app, and someone asked why a tech had that Saturday slot. Quick one, a member had a go at me about it at the desk this afternoon.
owner: ha. the calendar should say it, then nobody thinks they've queue-jumped
agent: Who made it, or just a mark?
owner: bookings made by a tech on someone's behalf are marked as such on the calendar, so nobody thinks the tech has jumped the queue.
agent: I'll add a small tag on those entries.

## D363 (2026-03-04)
owner: drafting the store prices with the treasurer. everything has the standard markup on it
agent: Earplugs, masks and gloves are in there at the same markup as the sandpaper.
owner: no, those at cost. we dont profit from people being safe
owner: the store sells earplugs, dust masks and nitrile gloves at cost with no markup, unlike everything else in there. safety kit shouldnt make us money.
agent: Okay, I'll set those three items apart in the price table.

## D364 (2026-03-08)
agent: A host said she can't run the evening class and also take names at the door. Could someone help her?
owner: a helper who can see who's coming and put in the turnout number. but only one, so it stays tidy, and they dont need a ticket or anything
owner: a host can add one co-host who sees the attendee list and can enter the turnout number. co-hosts dont need to be trainers.
agent: Okay, I'll add a co-host picker to the class form.

## D365 (2026-03-09)
owner: tuesday quarter to ten nag went out and half the room was still sawing. nobody looks at their phone mid-job
agent: It's only a push and an email.
owner: we have the entrance tablet and the screen in the workshop. put it on both
owner: the quarter to ten nag now also flashes on the entrance tablet and the workshop screen, half the stragglers never look at their phone.
agent: Okay, I'll make the flash a big banner.

## D366 (2026-03-10)
agent: The entrance tablet page has opening hours, the rules and a link for the incident form. Anything else?
owner: now you mention it, nobody knows where the first aid boxes are. and the nearest hospital
owner: adding the first aid kit locations and the nearest a&e to the footer of the entrance tablet's page. tiny text but its there.
agent: I'll set it in small type under the links. What do I put for the locations?
owner: i'll send you the list tonight

## D367 (2026-03-10)
owner: somebody asked if they can get reminders two hours before instead of a day before. then someone else wants them off entirely. i can see where this goes Also the email list is on its third complaint this week, so I get the temptation to do something about it.
agent: It could grow into a whole preferences page.
owner: members can choose to get booking reminders at 24 hours or not at all. no other timings, i am not building a settings maze.
agent: Okay. I'll make it a single switch on the profile.

## D368 (2026-03-13)
agent: Treasurer's away with flu and the standing orders list is waiting for approval. Nobody else has her rights.
owner: chair should be able to cover. not forever, a week at most. and it needs to show it's a cover
owner: the chair can stand in as treasurer or safety officer for up to seven days when someone is ill, and the app shows 'acting' next to it.
agent: Okay, I'll put the label next to the chair's name on those screens.

## D369 (2026-03-14)
owner: somebody returned the coping saw and said the blade was blunt, so we should replace it
agent: Blades are listed as part of the saw in the library records.
owner: no, they're consumable. the loan is the frame, the bits you buy
owner: consumable bits that go with a library tool, like coping saw blades, arent part of the loan. buy them from the store.
agent: I'll tidy that on the tool pages and link them to the store.

## D370 (2026-03-15)
agent: Prices are currently set in three places, the store page, the plan list and a config file. It's easy to drift. I found a stray price in the plan list this morning that was a pound off from the website, which is what got me looking.
owner: one screen, the treasurer only. and i want a trail of who changed what
owner: the price table lives on one admin screen and only the treasurer can edit it. every edit lands in the audit log.
agent: Okay, I'll move all three onto it.

## D371 (2026-03-16)
owner: a guy turned up asking for the welding bay for tig because he had the welding ticket
agent: It's one ticket for the bay at the moment, and tig was never separate.
owner: mig only. tig needs its own, got two people who can teach it
owner: the welding ticket covers mig only. tig is a separate ticket and there are two people who can teach it.
agent: I'll split it into two tickets.

## D372 (2026-03-17)
agent: I was going to put a kiln firing log in the app so people tap in the cone and the temperature.
owner: tbh clay hands and tablets dont mix. we have a book chained to it already
agent: So the app stays out of it.
owner: the kiln log is a paper book chained to the kiln and it stays paper. clay hands and tablets dont mix.
agent: Fine, I'll leave the kiln page as a booking calendar only.

## D373 (2026-03-19)
owner: finally shredded the old paper forms. scanned them all first I haven't opened the scans yet, but the shredder bin apparently got emptied this afternoon.
agent: Where should the scans go? There's an uploads area with the admin documents.
owner: put them there but nobody except the chair sees them. addresses and so on
owner: the old paper membership forms were scanned, checked and shredded. the scans sit with the uploaded files, visible to the chair only.
agent: I'll set the folder permissions accordingly.

## D374 (2026-03-20)
agent: The door tally said eleven last night when the keyholder counted nine heads. There's no way to fix it. I was on the tablet at the time, so I could see the number sitting there looking wrong while he stood next to it.
owner: he should just change it. but we need to know who did
owner: if the tally and a head count disagree the keyholder can correct the tally by hand, and the correction is logged with their name.
agent: Okay, I'll add the edit option to the keyholder's screen.

## D375 (2026-03-22)
owner: junior club is full and there's a list of eleven kids. a parent asked if her second child gets in because the first is already there
agent: The list has no order rule yet. I assumed first come first served.
owner: right, offered in order. we argued about siblings for an hour on thursday
owner: junior club has a waiting list and places are offered in order. siblings of current kids dont jump it, we argued about that for an hour.
agent: Understood, I'll keep the order by sign-up date.

## D376 (2026-03-22)
agent: The booking screen lists the textiles corner and the electronics bench with a time grid, same as the machines. Nobody has booked either one.
owner: right, i was going to say add them as a bookable thing for busy days. but they are open benches, the desk would hate the admin
owner: the textiles corner and electronics bench are open benches, no booking, first come. the app just lists what kit is there.
agent: Okay, I'll list them with the kit on a plain page.

## D377 (2026-03-23)
owner: a volunteer asked if he can take a roll of tape and pay on friday. tbh i said sure and then felt bad
agent: The store doesn't allow a negative balance for members, but staff accounts could go over.
owner: nope. the treasurer was clear about this and i agree
owner: the store never sells anything on credit to anyone, staff included. the treasurer's words, not mine. if your balance is short you top up, same as everyone.
agent: I'll turn off that exception for staff.

## D378 (2026-03-23)
agent: Someone asked about posting a recording of the sourdough class. The listing form has no field about filming. It came up in the chat and I'd rather have something to say back than make it up on the spot.
owner: ha no. we dont record classes unless the whole room says yes first, and never the kids club
owner: recorded classes arent a thing. no filming of sessions without everyone in the room agreeing first, and never the junior club.
agent: Okay, I'll leave out any recording field.

## D379 (2026-03-26)
owner: i want a members list so people can find the arduino person. but im nervous it shows too much
agent: The profile has name, photo, email and the new ask me about line. A directory could show whichever of those.
owner: only if they've opted in, and just the display name and the ask line
owner: the members' directory is opt in and shows display name and the 'ask me about' line only. no photos, no contact details.
agent: Alright, I'll build it from the opted-in profiles only.

## D380 (2026-03-27)
agent: A member asked if she can see what the report on her fall said. It's marked restricted.
owner: she was there, it's her incident. just not a hand-me-down copy, the safety officer sits down with her and shows her all of it
owner: a member can ask to read the report about their own incident and the safety officer shows them the full version of it.
agent: Okay, I'll add a request button on her own incident.

## D381 (2026-03-28)
owner: the chair keeps wanting to find an old newsletter she wrote. its in a google drive nobody can find I finally found the old issues in a folder under someone's downloads, nineteen of them, all as pdf files.
agent: I can put them on the site as pages. Should anyone be able to read them?
owner: the newsletter archive is on the website for logged-in members only, back to the first issue. the chair likes being quoted.
agent: Okay, I'll import them from the first issue.

## D382 (2026-03-28)
agent: The new treasurer-elect is on the committee and asked why she can't open the member list. The committee role is set to read everything.
owner: oh no, thats a bug. being on the committee is not an admin login. dashboard and thats it, apart from chair and treasurer
owner: committee members who arent the chair or treasurer have no extra powers in the app beyond the dashboard. being elected isnt an admin login.
agent: I'll tighten the committee role and test it with her account.

## D383 (2026-03-29)
owner: someone checked out a torque wrench and dropped it on concrete. sob
agent: The library treats all tools the same at the desk. It doesn't distinguish fragile ones.
owner: the two torque wrenches and the moisture meter should need a tech to hand them over
owner: the library's two torque wrenches and the moisture meter are 'ask a tech' loans because they are easy to ruin. tech ticks a box at checkout.
agent: I'll add the flag to those three tools.

## D384 (2026-03-29)
agent: I cancelled a test invoice and the next one reused the number. The sequence has a hole. It only happened on my test copy, thankfully, I was poking at the invoice screen anyway.
owner: examiner will spot that straight away. no gaps. a cancelled one keeps its number
agent: Shown as cancelled?
owner: invoices are numbered in one sequence with no gaps. a cancelled invoice keeps its number and says cancelled. the examiner checks for exactly that.
agent: Okay, I'll change the numbering so a number is never freed up.

## D385 (2026-03-29)
owner: the trainer had to stop an induction halfway when the fire alarm went. app just showed it as not done
agent: Right, it records complete or nothing. Do you want a way to park it?
owner: yes, finish another day. but not forever, they forget it
owner: a trainer can pause an induction halfway and finish it another day. the half-done state lasts thirty days then starts over.
agent: Fine, I'll show the half-done ones on the trainer's page.

## D386 (2026-03-30)
agent: The spray gun got water in it from the compressor. I looked at the closing checklist and draining it isn't on there. I was reading through the closing list as it is now, which has about a dozen lines, mostly lights and the heating.
owner: yeah that's what wrecked it. the gun was only a month old
owner: the compressor is drained every friday by the closing keyholder and its on their checklist. water in the lines wrecked a spray gun.
agent: Okay, I'll add the checklist line.

## D387 (2026-03-31)
owner: one email said 04/05 and three people turned up on the fifth of april, the class was the fourth of may. embarrassing Worth noting I'd just been looking at the booking confirmation templates when you mentioned it.
agent: The templates use whatever the server locale gives, which is American.
owner: fix it everywhere, not just the emails
owner: dates everywhere are shown day month year and times in 24 hour. one american style date in an email and three people turned up on the wrong day.
agent: Okay, I'll set it in the shared date formatter.

## D388 (2026-04-01)
agent: The readers go green for good and red for refused. Do you want a sound as well? I've been testing the reader firmware on the bench all morning, it is quite loud on that setting.
owner: i was going to say a single beep for everything. but we have deaf members, so the light has to say it too
owner: the reader beeps twice for a refused tap and once for good. deaf members get the red light, which is why it has both.
agent: Okay, I'll set the buzzer pattern for each case.

## D389 (2026-04-03)
owner: a mum asked if she can put her son on hold over summer without losing his place. hm I wasn't sure what to tell her, which is why I asked, and I said I'd get back to her tonight.
agent: At the moment a missed session just counts as a miss.
owner: holidays happen. some pause is fine, not unlimited
owner: a parent can pause their kid's club place for up to four sessions a year without losing it. holidays happen.
agent: Understood, I'll add a pause button on the parent's page.

## D390 (2026-04-04)
agent: The photo booth corner isn't in the app. The etsy sellers booked it through the group chat. I took a look at how they'd been using it, it's the lights, a backdrop stand and a table, nothing exotic.
owner: it should be bookable. they are always at it. no ticket needed
agent: What size slots?
owner: the photo booth corner, lights and backdrop, is bookable in half hours and needs no ticket. popular with the etsy sellers.
agent: Okay, I'll add it to the calendar as its own resource.

## D391 (2026-04-05)
owner: a member wants ten sheets of ply for a build. with the markup it's pricey
agent: I can see the store has the same markup on everything, no matter the quantity.
owner: bulk should be cheaper if they plan ahead. a week, through a tech
owner: bulk buys of sheet, ten or more of the same, get the ten percent markup dropped if ordered a week ahead through a tech.
agent: Okay, I'll add a bulk order form for the techs.

## D392 (2026-04-05)
agent: Class listings can now say what people take home. Should the materials list be on the listing too? The materials box exists on the form already, it's just never shown to anyone, which seems like a waste.
owner: yes, then people who have timber lying around can bring it. not for laser classes, obviously
owner: class materials lists are shown on the listing so people can bring their own timber if they prefer. not for laser classes obviously.
agent: Okay, I'll put the list under the description.

## D393 (2026-04-05)
owner: two women have asked if their name has to show on the booking calendar. one has an ex who turns up
agent: The calendar shows first name and initial. I could add an option on the profile.
owner: yes. 'member' instead of the first name, theirs to choose. no questions asked, thats enough reason
owner: a member can hide their first name from the booking calendar and show as 'member' instead. two people asked for stalker reasons and thats enough.
agent: Okay, I'll add the toggle.

## D394 (2026-04-06)
agent: The contact form at the bottom of the pages goes to the shared inbox, which four people read.
owner: ok but for safety stuff, thats not right. some things people wont say to a shared mailbox
agent: Where do you want it?
owner: the safety officer's contact form is on every page footer. it goes to them alone, not the shared inbox. some things people wont say to a shared mailbox.
agent: Alright, I'll set up the form so it bypasses the inbox.

## D395 (2026-04-07)
owner: the committee email page lets them switch off categories. i saw 'receipts' was in the list I was clicking through that page on my phone while having lunch, so I might be missing something.
agent: Yes, every notification type has a switch, receipts included.
owner: ah no, someone could kill the invoice emails by accident
owner: emails about someone's own money, invoices and top-up receipts, are never switched off by the committee page. they are records.
agent: Okay, I'll take those two off the page.

## D396 (2026-04-08)
agent: I've drafted the role list. Is the rota lead its own role or part of another? I looked at the old list again this morning and the descriptions we wrote last month are still sitting there.
owner: own role. also youth lead, safeguarding lead and guide. that's it, the chair keeps asking for another one
owner: the role list now has youth lead, safeguarding lead, guide and rota lead on top of the original seven. thats enough, no more roles this year.
agent: Okay, I'll add the four to the role list.

## D397 (2026-04-08)
owner: a woman turned up for a drill wednesday morning and the library was shut. there was no desk volunteer
agent: The page does show it as grey when nobody's in, but she'd have had to check.
owner: tell people the evening before if there's no desk volunteer before noon
owner: library opening is tied to the desk, so on days with no desk volunteer before noon the page says so the evening before.
agent: Okay, I'll add that to the evening-before notice.

## D398 (2026-04-08)
agent: The examiner's list asks for the full ledger. My export has the member names in the rows. I ran a test export on the sandbox copy of the books this morning and the file opened okay in a spreadsheet.
owner: can't send names to someone outside. amounts, dates, categories and the member numbers
owner: year end: the treasurer exports the ledger as csv for the independent examiner. amounts, dates, categories, member numbers, no names.
agent: Okay, I'll build it as a download in the treasurer's section.

## D399 (2026-04-08)
owner: the planer had a crappy induction last month. the content has been the same since we started I got a look at the old content pages and a couple of them are clearly from the original induction notes.
agent: There's no schedule for reviewing it.
owner: monthly, one machine each time with its trainers, safety officer leads
owner: the safety officer reviews one machine's induction content each month with its trainers. twelve machines a year gets round most of it.
agent: I'll set up a reminder to them each month for the next machine.

## D400 (2026-04-10)
agent: I updated the privacy notice yesterday, which makes three versions now, and the page only shows the latest. I only noticed because I scrolled to the bottom of the page and there was nothing there, which seemed odd.
owner: we should be able to see what changed and when. at the bottom
owner: the privacy notice has a change log at the bottom with dates. every edit to it gets a line there and a mention in the next newsletter.
agent: Okay, I'll start the log from the first edit.