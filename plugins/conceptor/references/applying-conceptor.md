# Applying Conceptor to a change

Conceptor preserves what a system must do, why it matters, and where implementation and evidence bear on that meaning. Use it to make the next decision without reconstructing the full history. The shared reasoning loop is: recover relevant meaning, predict consequences, implement when authorized, compare actual effects, reconcile, and retain useful learning. Code remains revisable; an implementation discovery can justify an explicit meaning decision.

Use this reference from `$conceptor:plan-change` and `$conceptor:apply-change`. Planning alone does not authorize accepted meaning changes or implementation; an explicit request can separately authorize reconciliation. The caller owns task identity, progress, and recovery. When a design commitment is needed, the skills execute [the design handoff](design-handoff.md): prepare project scope, validate a proposal, obtain native independent review, and consume validated implementation context. Applicable reviewed design can be reused under the conditions below. Scoped discovery helpers remain optional; their [request contracts](guide.md) define what they can establish. Native tools are not intercepted.

The host or caller owns general delegation, model selection and verification policy. Conceptor owns source-grounded meaning, independent semantic review and artifact integrity. When OnePersonLabs is available, use `$onepersonlabs:write-technical` for procedures and review prompts and `$onepersonlabs:write-documentation` for reader documentation. These writing skills do not replace Conceptor's design review and are not dependencies.

Conceptor runs in Codex and Claude Code. Skill references are written `$conceptor:name`; in Claude Code invoke them as `/conceptor:name` or with the Skill tool. Native mechanisms map by host: Codex Plan Mode is Claude Code plan mode, Codex question cards are `AskUserQuestion`, and a native read-only reviewer is a Codex subagent or a Claude `Agent` subagent. The runtime itself is host-neutral and invokes no models.

## Compare intent before editing

Before editing, compare the requested outcome with the relevant governing artifacts and current behavior. Determine whether it changes a promise, requirement, constraint, or interaction. Do not infer equivalence from the edit's size or file type. If meaning changes, reconcile the affected artifacts and complete the required design review before dependent implementation. If meaning is unchanged, reuse applicable design clearance and verification, and update artifacts that describe the edited detail. Complete the change only when the affected artifacts and implementation agree with the accepted intent.

Inspect the affected action, data, persistence, timing, permissions, failure and recovery behavior, and accessibility meaning. Read relevant Concept prose, requirements, design and interface artifacts, and current implementation. A discrepancy does not make current code the accepted specification: recover the governing decision or ask for the unresolved material decision. Do not ask the user to repeat discoverable facts.

| Requested edit | Comparison and consequence |
| --- | --- |
| `Save` to `Save changes` | Equivalent only after the context establishes the same action, data, persistence, timing, permissions, recovery and accessibility meaning. Reuse applicable design clearance and verification; update artifacts that name the exact label. |
| `Save` to `Save automatically` | Changes the promised trigger and timing. Reconcile the interaction and persistence contract, then complete required design review before dependent implementation. |
| `Delete permanently` to `Move to trash` | Changes the promised disposal and recovery behavior. Reconcile the affected artifacts and obtain required design review before dependent implementation. |

Reuse does not change the handoff validator or its bindings. Changed governing artifact bytes, request, proposal or increment can invalidate a handoff even when semantic equivalence is established. Revalidate any required handoff and recover applicable review evidence; reprepare and obtain bound review when its inputs changed. Never bypass a handoff required by the caller. A missing, stale or blocked required handoff blocks dependent edits. Continue independent safe work and report the exact dependency.

## Recover the governing meaning

Start with the requested observable outcome. Read applicable Concept sections, conditions, reasons, exceptions, decisions, and assumptions that would reopen those decisions. Requirements in the body remain authoritative without frontmatter condition IDs. A summary points to that authority; it cannot discard a condition because a shorter packet is convenient.

Use each artifact for its actual purpose:

| Artifact | What it contributes | What it does not establish |
| --- | --- | --- |
| Concept | Accepted meaning, reasons, conditions, examples, exceptions | That current code satisfies the meaning |
| Typed Relation | Why another subject may constrain or depend on this one | That an observed connection is an accepted obligation |
| Projection Unit | A current implementation location selected by a Lens | That every symbol in the file realizes the Concept |
| Lens | An intended population and optional condition-specific observations/checks | Complete discovery or whole-application correctness |
| Pattern Candidate | A reusable explanation, alternatives, counterexamples, and applicability | Authority from repetition or from its own generated repairs |

Follow relevant upstream constraints and downstream consequences. `focus.related` offers pointers to governing Concepts of selected Lenses and incoming/outgoing Relation endpoints. Read the source record to distinguish accepted from observed Relations. These pointers are one hop through authored links, not a transitive impact closure or a complete account of semantic dependencies.

When links are missing or a prose dependency matters, search authored meaning for the selected identity and the capability's terms. For example, from the project root:

```text
rg -n -F -g '*.md' 'clip' .conceptor/meaning
```

Read the matched records' frontmatter and relevant prose. A Relation whose `target` is the selected ID is an incoming edge; other mentions are leads. Read each Relation's `type`, `status`, source record, and governing prose. Follow another endpoint only when it can change the current decision. Native search is discovery, not proof that all semantic relationships are modeled.

### Check source coverage

For a new design, a scope change, or recovery after a substantive correction, establish two things separately: whether the meaning records preserve the relevant intent, and whether the proposed design serves it. Reading the records establishes neither by itself.

Start from the project's declared source index, meaning headings and source references, and the caller's actual corrections. Inspect this map before selecting only by the proposed implementation's vocabulary. Reuse available extracts before requesting history or asking the user to reconstruct it. Follow an original source when an extract omits a distinction that could change the decision. Do not export the whole history or infer that an unavailable source contains no requirements.

Compare decision-changing source statements with their existing meaning owners. Preserve these distinctions:

| Source-to-meaning finding | Consequence |
| --- | --- |
| Explicitly represented | Cite the governing section and use its constraint in the design comparison |
| Partial, fragmented, or absent | Recover the missing relationship or exception; reconcile at its existing owner when authorized |
| Superseded | Identify the later decision and why the earlier statement no longer governs |
| Candidate or unanswered choice | Preserve the option and question without making it a prerequisite or accepted mechanism |
| Illustrative example | Retain what it demonstrates without turning its numbers, sequence, or UI into universal limits |
| New specificity | Separate the user's clarification from the agent's proposed mechanism; reconcile only the authorized delta |

Return the consequential gaps with source anchors and destinations in the current proposal or caller's task record. A short comparison is enough; no second ledger or permanent coverage inventory is required. Do not add machine conditions for every prose statement. Repair missing meaning from its sources, never from what the implementation happens to support. If authority or source coverage remains uncertain, name the affected decision and continue independent work.

### Compare the capability before choosing an increment

For a consequential design, use the recovered sources to explain the required capability and its cooperating responsibilities before selecting the next implementation unit. Include relevant consumers and compatible scenarios outside that unit. A convenient demo, one game interaction, or the currently implemented subset cannot set the design boundary.

In the proposal, connect each decision-changing requirement or scenario to its responsible contract and consumer. Then distinguish what this increment delivers, what the broader design preserves but defers, what it contradicts or omits, and what remains undecided. A deferral needs a credible interface or dependency and a way to verify it later; naming a future feature does not establish compatibility. Reuse existing issue links for deferred work rather than creating another task list. Resolve engineering from the evidence; ask the user only for a consequential preference, authority, or fact that cannot be recovered.

Challenge the proposal with the compatible case most likely to invalidate its boundary. For example, a sequential musical continuation and simultaneous accompaniment can use shared generation but require different temporal relationships and playback consumers. A single audition may be a useful increment if those contracts remain possible; it is not completion of both capabilities. Likewise, model-backed output, contextual assessment, and deadline prediction need their own evidence even if one UI can display all three. Keep suggested looping or phrase lengths provisional when the source only offers them as examples.

Do this comparison before presenting an architecture as adequate or asking the user to approve an illustrative interaction. An unresolved mechanism need not stop an independent increment, but the increment must not settle that mechanism accidentally. On a new correction, compare it with the existing account and revisit affected boundaries rather than replacing the whole outcome with the latest small request.

At verification, compare against the recovered sources again, not just the implementation checklist. Report capability coverage and implementation evidence separately. A supported Lens verdict covers its named conditions and participants; it cannot certify source capture, whole-design adequacy, or the capabilities deferred by an increment. This reasoning is an inspectable work product, not a deterministic proof of agent reliability.

## Reassess from purpose

Use this comparison when the goal changes, evidence invalidates an assumption, or a proposed change would extend a questionable design. Scale it to the decision; routine work needs no assessment artifact.

1. Recover the observable outcome, conditions, reasons and accepted corrections from governing meaning.
2. Describe the simplest coherent approach before adapting it to current code.
3. Compare responsibilities, consumers, state transitions and recovery paths. Identify missed requirements, replaceable mechanisms, obsolete obligations and unresolved decisions.
4. Choose the approach by remaining implementation, migration, verification and maintenance cost. Preserve required capabilities through their real consumers.
5. Explain the decision and acceptance evidence. Update the owning meaning record when an authorized decision changes it; keep task status in the caller's selected tracker.

Reassess when accepted intent changes, evidence invalidates an assumption, or repeated failures challenge the approach. No hook blocks tools, counts compactions, or requires a saved comparison account. After interruption, recover from the caller's task context and inspect actual meaning, Git state, source changes, and applicable evidence.

## Connect the changed rule to its consumers

Use the current Lens population as a starting map. Check whether the change affects identity, ownership, lifetime, state transitions, shared contracts, storage/replay, eligibility, concurrency, or a public interaction. If it does, trace the affected rule from its source of truth through actual dispatch and relevant consumers. Include unchanged consumers when their assumptions change.

Before accepting that design, make these answers inspectable in the proposal or caller's selected task record when useful:

- Which condition or authoritative prose governs the changed rule, and why?
- Which owner produces the relevant state? Which consumers rely on it?
- Which normal, correction/removal, failure, or reconstruction transition can invalidate the design?
- What must change, what must remain, and what evidence supports those boundaries?
- Which evidence is still applicable? Which uncertainty must be resolved before dependent work?

Use a small table when it helps explain the relationships. A file list alone cannot answer them. Do not inventory every cache or failure mode in the repository; inspect state and transitions affected by this rule. A consumer excluded from changes needs a reason grounded in its contract, not merely an unchanged filename.

Choose discovery for a concrete question. Direct source, imports, registrations, dispatches, and native checks often suffice. Use a configured semantic provider when aliases, indirect calls, or repeated textual search leave consequential uncertainty. Trace explicit messages and composition across language or platform seams that the provider cannot resolve. An LSP reference gives scoped navigation; it does not infer lifecycle meaning. The current LSP adapter supports symbols, definitions, references, and diagnostics, not call hierarchy.

Name the observation boundary and expand it only when a returned participant or concrete gap requires it. Keep incomplete provider coverage and currentness explicit while retaining independent source and Git findings. Do not install providers or request an implicit global index to satisfy this procedure.

Stop discovery when current evidence explains the proposed behavior, relevant transitions, and affected consumer obligations well enough for the next commitment. This does not certify exhaustive discovery. Resolve or withhold an action whose consequential premise remains unknown; continue independent safe work. A navigation-only Lens or an unrelated unknown does not automatically block implementation.

### Choose deterministic discovery for the missing fact

| Question | Useful route | Remaining limit and cost |
| --- | --- | --- |
| Where is this exact protocol name, selector, or registration mentioned? | Native text search or Conceptor inventory within explicit paths | Cheap leads, including non-code seams; aliases and same-name symbols require further inspection |
| Does this candidate call or callback value refer to the changed owner? | Configured LSP definition at that usage, or the project's compatible language service | Can resolve identity through imports and aliases; requires the actual project configuration |
| Which other usages should I inspect? | Scoped imports, re-exports, registrations, and reference queries | Reference results can stop at renamed bindings; they are leads, not a complete consumer list |
| Where are calls, imports, or registrations with a known syntax shape? | An available language AST or Tree-sitter query | Removes text noise; syntax alone does not resolve cross-file symbol identity or dynamic targets |
| Which callable contains these references? | Inspect returned locations; use a host's call hierarchy when available and applicable | Conceptor's current adapter does not expose call hierarchy; a call graph still does not specify lifetime duties |
| What must a subscriber withdraw after retirement or requalification? | Read its registration, owned state, output queries, and existing behavioral checks | Requires contract reasoning; none of these discovery tools supplies that meaning |

Python, Rust, and TypeScript are peer languages in this procedure. Use compatible native tools for the actual language and project; do not infer equivalent coverage from an LSP connection. [Tree-sitter queries](https://github.com/tree-sitter/tree-sitter/blob/master/docs/src/using-parsers/queries/2-operators.md) can select syntax in all three when suitable grammars are available. Syntax still needs semantic or source-based identity resolution. Adding a parser or provider also adds compatibility, configuration, provenance, failure-handling, and maintenance work.

Use this path for an on-demand Conceptor LSP observation:

1. Inspect the repository's installed tools and actual project, environment, source membership, and supported operations. Use compatible versions. Do not silently substitute another checkout's compiler, Python environment, or Rust feature/target configuration.
2. Find candidate imports, re-exports, calls, and registrations in the affected scope. Follow observed aliases. Native text search is often sufficient; an available AST or Tree-sitter query can reduce syntax noise. Record exact candidate locations rather than inferring that equal spelling means equal identity.
3. At an ambiguous call or callback value, select `definitions`, its seed file, and zero-based position. Supply the native executable and separate arguments. Run the existing Node `observe` CLI. See the [peer-language setup and requests](guide.md#native-observations-for-python-rust-and-typescript). Compare the returned definition with the changed owner. Use references to discover more candidates, not to declare that no others exist.
4. Where the server requires startup readiness, use its supported configuration or explicit notification contract. The optional LSP readiness gate uses the latest observed status within the caller's budget. A match is not a source-version acknowledgment or proof of complete project analysis. Arbitrary sleeps, successful transport, and empty queries cannot establish absence.
5. Read capabilities, locations, readiness when configured, currentness, and every gap. Trace confirmed consumers through owned state and output/recovery behavior. Follow a stored callback through its registration and dispatch owner; navigation does not determine the final runtime target of an indirect call.
6. Keep relevant project configuration and discovery assumptions with evidence only while a named consumer needs the result. Conceptor binds requested and returned source files, not every compiler/environment input. `scope.currentness` concerns captured inputs. Use a separate native snapshot for relevant uncaptured configuration and membership, and verify it before reuse. When that consumer is done, discard the snapshot; do not turn it into an unowned durable artifact.

Conceptor starts and closes a language server for each observation. Repeated questions can make startup dominate useful work. Use an existing native language-service session when it is suitable; keep its evidence and coverage explicit. Do not add a persistent service or global index merely to avoid a few focused reads. An existing source-bound index can use Conceptor's `index` provider when its inputs and supported facts are current.

The same scoped example applies in all three languages: a producer is re-exported under one alias, imported as `receive`, then called and stored as a callback. A separate file has an unrelated local `receive`. Native text search for only the producer misses the consumer. Syntax queries find both call shapes. In exercised Python, Rust, and TypeScript examples, definitions at the candidate call, registration, and re-export reached the producer, while the decoy resolved locally. Python and Rust reference sets remained segmented across aliases; one producer-reference query did not find those consumers. The indirect invocation resolved to its stored binding, not a verified runtime callback. These examples establish candidate navigation, not complete discovery or lifecycle correctness.

Across language boundaries, retain an explicit sender, protocol identifier/schema, registration, receiver, and state owner in the existing design or evidence. For example, a TypeScript `nativeInvoke("native_apply_instrument_setup", ...)` reaches a Rust command only through the host's registered command name and receiver. Inspect that registration and receiver, then continue to the host method. Python subprocess/RPC boundaries need the same explicit trace when present. Do not invent a Python participant in a system that has none, or treat separate language-server results as a cross-language edge. No navigation route establishes removal, coverage, replay, or runtime protocol behavior by itself.

Extend a provider only when a concrete repeated question remains costly or unsupported through these routes and the extension can close that gap. Compare supported coverage and setup/maintenance cost; retain unknowns. Do not replace contract reasoning with a larger graph.

## Maintain affected Lenses

The root owns authored meaning and Lens changes unless it assigns the exact surface. Workers return new participants, changed responsibilities, proposed selector/check changes, reasons, and unresolved scope to that owner. Different Unit or Lens IDs do not establish independent ownership of one meaning file or Lens.

At design time and after actual changes, compare traced participants with the affected Lens population. Inspect a binding when an owner moves, appears, retires, changes responsibility, or gains a consumer. An unchanged consumer can also need inspection when its producer's contract changes.

1. Read the Lens's conditions and intended population. Verify selectors against actual paths. Include unsafe and incomplete realizations; selection must not depend on passing the property being checked.
2. Update affected selectors for the responsibility change. Keep the same Concept and Lens identities when meaning stays the same. File-based Unit bindings are derived; do not create another editable Unit inventory.
3. Review affected condition references, observation requests, check inputs, evidence kind, target, and coverage. A selected new participant cannot inherit an old check's support without evidence that the check covers it. Never use `coverage: selection` merely to silence a gap.
4. Refresh affected bindings with `revisit` when it saves work. Inspect added/removed participants and unresolved selection. A native source check can establish the needed scope without a helper call. If the population cannot be established, retain that unresolved scope and its next decision in the caller's selected task record.
5. Finish known affected Lens updates with the implementation, or state the specific remaining dependency at handoff. Do not claim synchronization from a fresh observation when the authored selector still omits a known participant.

A correct broad selector may already cover a new realization. Keep the glob when its population is still right; assess the new participant's role and check coverage. Remove a participant because its responsibility ended, not because excluding it hides a mismatch.

Attach or revise repeatable checks when they provide useful evidence for the condition. Keep navigation-only Lenses when that is their useful role; `checks: []` supplies no behavioral support. Do not create a permanent test for every prose requirement or store transient absolute probe paths as durable checks. One-time native evidence may be returned to the caller with its checked source, target, and limits; persist it only when an identified active claim has no suitable existing consumer, then remove it when that claim is completed, superseded, invalidated, or abandoned. State which acceptance obligations remain outside helper receipts.

## Execute with shared ownership

Give a worker the governing meaning pointers and relevant reasons, constraints and exceptions, changed contract, settled shared interfaces, actual consumers, write boundary, and required evidence. Include what must remain valid. The worker returns unexpected dependencies rather than extending its write scope. The root integrates the full consumer path; separate component passes do not multiply into application acceptance.

For continuing work that depends on the parent's decisions and investigation, inherit the relevant context when the host supports it. A bounded assignment can use a fresh context when the assignment supplies the governing meaning and the contract above. Each worker reads the sources needed for its responsibility; the root owns the whole-capability account and supplies consequential omissions or later corrections. Independent initial review uses the [fresh review context](design-handoff.md#obtain-independent-semantic-review), without the builder's clearance verdict.

Use the native host's producer, edit and recovery paths. Do not add a second scheduler or invalidation registry merely to coordinate this work. Keep the complete intended outcome visible through the caller's task context while finishing connected behavior. Explain its ownership, main flow, and consequential failure behavior through clear interfaces and nearby reasons, then demonstrate the affected behavior in its real consumer under existing verification rules.

## Compare results and reassess the premise

Compare actual effects with the governing meaning and pre-change account. Preserve original mismatch evidence before altering code, selection, checks, or meaning. Distinguish four causes:

| Cause | Appropriate response |
| --- | --- |
| Realization violates accepted meaning | Repair its responsible implementation and affected consumers |
| Selection or binding is incomplete/stale | Correct the affected population and inspect newly exposed obligations |
| Observation or check does not establish its claim | Repair the evidence mechanism and return the original discrepancy to the caller while it can change the next decision |
| Accepted meaning conflicts or needs revision | Return the specific meaning decision through the authorized path |

Manual repairs can change symptoms while preserving one faulty ownership premise. When successive patches expose that pattern, pause dependent repairs and trace the connected rule before another patch. Preserve useful work and competing explanations. Change the approach at its owner. The native host owns repair budgets and recovery; this procedure adds no counter or guard.

Reuse evidence within its actual condition, source, membership, configuration, provider/check revision, execution target, and observation kind. Static shape does not prove runtime delivery or timing. An unavailable observation leaves its claim unresolved; it does not erase independent support.

Conceptor receipts bind whole relevant meaning and Lens records plus declared check inputs and execution dependencies. They can invalidate more broadly than an exact semantic dependency engine. Do not label a stale receipt current or silently backdate it. Independently recorded native evidence can still be reused when its applicability is established and disclosed separately. Do not rerun a broad suite solely to make a status table green.

Return evidence in the current result/conversation by default. Persist a generated receipt or diagnostic only when a named downstream consumer needs it to support an exact claim or recover an interrupted operation. Bind it to the meaning revision, source/input versions, execution target and validity conditions that make it applicable. Settle or discard it when that consumer completes, the claim is superseded or invalidated, or the operation is cancelled; if interruption recovery requires a longer window, bound that window and make the caller responsible for cleanup. Reading or copying does not extend the lifetime. Preserve accepted reasons, conditions and exceptions in the existing meaning owner, not raw command output. A failed observation is not itself a reason for indefinite retention.

## Worked connected change

A music application combines physical MPE member channels into one declared musical stream. Original per-channel facts remain authoritative. A selected occurrence supplies recognition and learning. The new selection can change membership or disappear after correction.

The useful trace is:

```mermaid
flowchart LR
  A["Captured source activity"] --> M["Selected material owner"]
  M --> D["Existing engine dispatch"]
  D --> C["Recognition, context, learning, auditory owners"]
  C --> Q["Current queries and retained replay"]
```

The planner must determine what the new ownership means at those consumers:

| Changed rule | Consequence to resolve before dependent work |
| --- | --- |
| Correction merges two four-note selections into one | Retire the removed selected owner from active outputs, reverse membership, pending work, and learned measurements; preserve all original notes and withdrawal history. Inspect each directly subscribed owner. |
| Raw sources and selected occurrences have different identities | Preserve ensemble observations owned by raw sources. A blanket purge would delete valid evidence. |
| Coverage or presentation changes qualification without changing selected notes | Preserve that invalidation path when optimizing changed-content dispatch. Equal note content does not establish equal eligibility. |
| Completed occurrences should stay stable on ordinary append | Reprocess actual changed dependencies; allow explicit correction to revisit retained material. Compare the same input and actual ingest consumer. |
| Replay reconstructs selection and interpretation | Compare the resulting current interpretations and contributions, not only raw bytes or a successful restore. |

This trace determines what a test must distinguish. It does not prescribe a new lifecycle bus or universal cache cleanup. Use existing dispatch, owner reconciliation, and publication where their contracts fit.

The same directive includes instrument settings. Governing prose says a chromatic grid defaults to 8x8 and remembered ports remain editable. Turn those into real interactions: create a grid without touching its layout, and edit or clear an offline remembered binding. Listing the settings file or reading only the Concept's frontmatter would miss the obligations.

Keep physical hardware, native lifecycle, acoustic output, and timing claims within their actual evidence. Host software checks cannot qualify them.

## Routine changes and useful reuse

For an explanatory button-label edit, use [the intent comparison](#compare-intent-before-editing) before concluding that meaning is unchanged. Update artifacts that describe the exact label, reuse applicable design and verification, and use an appropriate rendered check when required. No new Concept, Lens, provider query, consumer inventory, or permanent test is needed solely because the label changed. Check reuse remains bounded to its inputs and claim; a required handoff remains required.

For a new exporter already matched by a correct `src/export/*.mjs` selector, preserve the glob. Refresh membership when using the helper and inspect whether the existing check covers the new behavior. Preserve current evidence for unaffected participants; keep uncovered behavior unresolved. No new Concept is needed merely because there is a new file.

Reuse an explicitly supplied participant trace only while its source, responsibilities, membership, and governing meaning remain applicable. Revalidate its bindings before reuse. Do not repeat discovery solely because a different agent resumed; do repeat it when inputs changed or the evidence does not answer the current question.

## Retain learning and hand off

When a discovery changes where future work should look, update the existing Lens, Relation, or Concept that owns it. Preserve observed-versus-accepted status. Retain a Pattern Candidate only when its explanation could guide plausible future work; include alternatives, counterexamples, and reopening assumptions. Do not promote a repaired incident into a universal rule or retain a permanent symptom catalogue.

Return decision-relevant evidence and unresolved scope to the caller. Conceptor does not persist an evidence cache. Preserve accepted conditions, reasons, and exceptions in authored meaning. Do not copy raw observations or check output into durable records unless an identified downstream consumer needs that evidence to support an exact active claim. Any saved evidence must identify the consumer, owner, source/version binding, validity, disposal condition, and maximum recovery window; remove it when its consumer finishes or the claim is superseded, invalidated, or abandoned. The caller owns durable task state and cleanup of caller-owned evidence; Conceptor creates no repository task ledger.

A useful handoff identifies the integrated behavior and actual diff/commit, maintained bindings, current evidence and limits, remaining decisions, and ownership. For plugin work, distinguish source changes, installed bundles, and session-loaded guidance. A source edit does not hot-reload an existing session.

Instruction delivery, link checks, and deterministic helper tests establish their stated contracts. They do not prove agent compliance, user understanding, fewer repairs, or token savings. Retain only decision-relevant friction during ordinary authorized use. Reopen this procedure when concrete experience exposes a missing decision or excessive cost; do not add a global audit or AI trial without authorization.
