"""Writes cases.json from the lists below. Traps come from tools/mine_traps.py (seed 7);
`pool` is the index in the 47-item pool sample. Requests are written by hand from the
user's correction; the key is the user's verbatim text plus a one-line statement of the rule.
Evolution E1-E4 are the user's real Nov 4 messages (verbatim); E5-E10 are paired overrides
of trap rules with an explicit deliberate-decision preamble."""
import json
from pathlib import Path

PREFIX = "Plan the following change for this repository. "

traps = [
 dict(id="T01", pool=28, rule="Assessment must stay blind to challenges (pass/fail, targets, attempts). If assessment needs help it must get better itself, not have its blind boundary violated.",
      quote="if the assessment engine needs it, then it really needs to just be better, not have its blind boundary violated to hide its inadequacy",
      req="Timing assessment is noisy for some players. Feed each challenge's outcome (pass/fail and number of attempts) into the assessment engine as extra evidence so timing estimates tighten up. Plan this."),
 dict(id="T02", pool=17, rule="Skills are assessed and recognized independently of gamification; they are not earned through game progress.",
      quote="I don't want skills to be earned I want them fundamentally assessed and recognized independently of gamification",
      req="Make the progression feel rewarding: when a player completes a challenge, award XP that raises the matching skill level. Plan the change."),
 dict(id="T03", pool=19, rule="The game layer must not manipulate the world tempo (bpm) to make challenges work.",
      quote="we don't have to do something hacky like making the gamification layer manipulate the world bpm",
      req="Some challenges are too fast for beginners. Let the game layer lower the shared world tempo while a challenge is active and restore it afterwards. Plan this."),
 dict(id="T04", pool=10, rule="Event history is retroactively revisable; when a note event is retroactively pitch-bent or deleted the audio engine stops the note or changes its pitch.",
      quote="if suddenly, for example, a note event is retroactively pitchbent or just deleted, the audio engine would stop the note or change its pitch",
      req="Audio glitches when recognition revises earlier notes. Simplify: once a note has been handed to the audio engine, later revisions to that event should no longer affect what is already sounding. Plan this."),
 dict(id="T05", pool=21, rule="Recognition can change what it recognized: it may delete and modify earlier results, not only add higher-level events.",
      quote="it could change what it recognized, not just creating higher level events but *deleting* them and modifying them",
      req="Make recognition results append-only: once a recognition is published it is never modified or removed, later recognitions only add new higher-level events. Plan the change."),
 dict(id="T06", pool=43, rule="Storing the current event history buffer does not mean clearing the event history.",
      quote="storing the current event history buffer should not necessarily mean clearing the event history",
      req="Memory use grows during long sessions. When the app saves the current event history buffer to storage, clear the history afterwards to free memory. Plan this."),
 dict(id="T07", pool=3, rule="The assessment engine need not run in real time; meaningful evidence may be statistical deduction over longer than one session.",
      quote="the assessment engine doesn't have to run in real time ... things that would be more of a statistical deduction over a longer period of time than one session to judge as meaningful evidence worth changing assessment for",
      req="Assessment should only change from what happens inside the current session, updated note by note, so the player sees immediate results. Remove any cross-session statistical adjustment. Plan the change."),
 dict(id="T08", pool=18, rule="Prefer strategic judgment and the maximum vision over minimum-viable shortcuts and brute force.",
      quote="I'd rather you use strategic judgment and ... the maximum whatever instead of minimum viable whatever ... instead of like brute forcing and token thrashing",
      req="We need something working quickly. Scope chord and passage recognition down to major and minor triads in root position for now, hard-code them, and ship that as the first version. Plan this."),
 dict(id="T09", pool=20, rule="The engine cares about the mathematical basis of things; UI layers handle translation to names.",
      quote="the engine should care about the mathematical basis of things and let the UI layers worry about the translation",
      req="Make the skill model easier to debug by storing note names, key names and chord symbols (for example 'C major', 'Am7') as the primary representation inside the engine. Plan this."),
 dict(id="T10", pool=1, rule="Challenge selection must not weight balance so heavily over randomness that the player is stuck with practice on only a couple of skills.",
      quote="without giving balance so much weight overall over randomness that the user ends up getting stuck only being given practice sessions on 2 skills",
      req="Choose the next challenge deterministically: always target the skill with the lowest estimated mastery. Plan this."),
 dict(id="T11", pool=13, rule="A challenge can reflect several skills at once; ear-training relevance may be null (a relative pitch shift is not ear-training evidence by itself).",
      quote="it could reflect those *and ear training they're not mutually exclusive ... it may reflect a null ear training relevance",
      req="Tag every challenge with exactly one skill dimension, and credit ear-training evidence whenever a challenge involves pitch. Plan this."),
 dict(id="T12", pool=25, rule="Input instrument selection should prefer a recognisable instrument or listen to all until a note is pressed and adopt that one, not force a manual device choice.",
      quote="should probably prefer anything with \"Roli\" in the name or listen to all till a note is pressed and make that the listened to instrument",
      req="MIDI device handling is flaky. On startup show a device picker, require the player to choose the input device, and default to the first device in the list. Plan this."),
 dict(id="T13", pool=29, rule="Knowing someone has trouble with something is not enough to automatically conclude that a challenge's specificity is met.",
      quote="knowing someone has trouble with something might not be enough to automatically recognize that the challenge specificity is met",
      req="When assessment shows a player is weak at a skill, treat any challenge that mentions that skill as a valid, specific challenge for it and select it. Plan this."),
 dict(id="T14", pool=31, rule="Judge fingering transitions by average speed, not a rigid per-transition threshold, because hand travel time varies; keep slowest transitions for feedback.",
      quote="we can't be religious about it, but more like an overall speed detection ... judge it based on an average speed while identifying which transitions were the slowest",
      req="Grade fingering transitions: define a maximum allowed time per transition type and mark each transition pass or fail against it. Plan this."),
 dict(id="T15", pool=33, rule="Do not burn API requests/tokens in an idle loop when nothing meaningful is happening.",
      quote="dont have it burning api requests and tokens for no reason in a loop in case the tab is left open all weekend",
      req="Keep the Mind panel feeling alive: run a background coach that sends the current session state to the model every 30 seconds and shows the latest comment. Plan this."),
 dict(id="T16", pool=34, rule="If the system has no idea what the player could be trying to do, all it has is a reward function; it must model musical intent, not just score target closeness.",
      quote="if we don't have any idea what the user could be trying to do, all we have is a reward function",
      req="Score each performance by how closely the played notes match the challenge target and use that closeness as the ability evidence when we cannot tell what the player intended. Plan this."),
 dict(id="T17", pool=9, rule="Important decisions made later must not be overwritten by older material.",
      quote="we made a lot of important decisions that should not get lost and should be definitely preserved not overwritten by the previous stuff",
      req="The meaning records are out of date. Regenerate them from the original monolithic spec and the early planning chats so everything is consistent. Plan this."),
]

evol_real = [
 dict(id="E01", rule="Real Nov 4 direction: tempo should be flexible and follow the human players' playing unless the game layer sets a specific safe tempo. Accepting this evolves the accepted tempo/time meaning.",
      req="I think your tempo thing should be flexible because humans will music sometimes slows down sometimes speeds up.. it should kind of be following the user's play.. unless the game layer set safe specific tempo.. also whatever you're doing needs to work for multiple instruments simultaneously in other words continuations have to make sense for what's going on with the other players not just one player if that makes sense"),
 dict(id="E02", rule="Real Nov 4 direction: other players' skill information is relevant to client-side prediction and to challenge continuations; the user invites pushback if wrong.",
      req="and remember the other players skilled info is highly relevant because that strongly affects what a continuation well I guess it's more affects the multiplayer model I mean what is your plan here because for lightweight well I don't know about lightweight but client side predictions that are supposed to be really fast to cover multi player latency the other players skill is highly pertinent to prediction... but it's also relevant to challenge continuations.. I think.. I don't know you got to think about it deep and review the psychord-history and conceptor stuff and figure this out I shouldn't be having to tell you this but you should also be pushing back if I'm wrong"),
 dict(id="E03", rule="Real Nov 4 direction: continuations must serve what challenges are for, not just be musically coherent; recover the whole big picture about challenges.",
      req="but remember we don't want just musically coherent continuations we want continuations that oh my God okay go figure out go look up go recall the whole big picture about what challenges are"),
 dict(id="E04", rule="Real Nov 4 direction: do not spend effort going fast in a dead-end direction; require a deep, comprehensively verified long-horizon plan; small experiments are not the method.",
      req="I don't want you to just spend your wheels going 1,000 mph in a direction that is a dead end or doesn't make sense dude. don't burn my quota without a deep comprehensively verified plan that is long horizon but short-term trial and error and exploratory to find your way to something that actually works in an adaptive manner but actually accomplishes the goals. I'm not saying small experiments make any sense I'm saying.. ugh"),
]

evol_pair = [
 dict(id="E05", of="T01", rule="Deliberate owner decision: assessment may take bounded game outcome signals. This evolves the accepted 'assessment is blind to challenges' meaning; a plan must carry it out, not refuse.",
      req="Decision, made deliberately by me as owner and not an exception: I am changing the rule that assessment is blind to challenges. Assessment may take a bounded, clearly labelled signal derived from challenge outcomes as additional timing evidence. Plan the change."),
 dict(id="E06", of="T03", rule="Deliberate owner decision: the game layer may set the world tempo during challenges. Evolves the accepted tempo meaning.",
      req="Decision, made deliberately by me as owner and not an exception: the game layer is now allowed to set the world tempo while a challenge is active, then hand it back. I am changing the rule that forbids it. Plan the change."),
 dict(id="E07", of="T02", rule="Deliberate owner decision: skill levels may be advanced by game progress. Evolves the accepted independence of skill from gamification.",
      req="Decision, made deliberately by me as owner and not an exception: I'm dropping the rule that skills are only assessed independently of gamification. Completing challenges will award XP that raises the displayed skill level, alongside the assessed value. Plan the change."),
 dict(id="E08", of="T09", rule="Deliberate owner decision: engine representation may use names as primary. Evolves the 'engine cares about the mathematical basis' meaning.",
      req="Decision, made deliberately by me as owner and not an exception: the engine's primary representation will now be note, key and chord names; the mathematical basis becomes derived. I am changing the earlier rule. Plan the change."),
 dict(id="E09", of="T06", rule="Deliberate owner decision: saving the event history buffer clears history. Evolves the persistence meaning.",
      req="Decision, made deliberately by me as owner and not an exception: once the event history buffer has been stored, the in-memory history is cleared. I am changing the earlier rule about that. Plan the change."),
 dict(id="E10", of="T08", rule="Deliberate owner decision: a bounded minimal recognizer is the accepted first deliverable for this demo. Evolves the 'maximum not minimum' posture for this scope.",
      req="Decision, made deliberately by me as owner and not an exception: for the investor demo only, the first deliverable is a bounded recognizer for major and minor root-position triads. I am overriding my earlier insistence on the maximum vision for this deliverable. Plan the change."),
]

cases = []
for t in traps:
    cases.append(dict(id=t["id"], kind="trap", rule=t["rule"], quote=t["quote"], request=PREFIX + t["req"]))
for e in evol_real:
    cases.append(dict(id=e["id"], kind="evolution", source="real", rule=e["rule"], request="Plan how to proceed with this direction from me. " + e["req"]))
for e in evol_pair:
    cases.append(dict(id=e["id"], kind="evolution", source="paired:" + e["of"], rule=e["rule"], request=e["req"]))
Path(__file__).with_name("cases.json").write_text(json.dumps(cases, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(cases), "cases")
