---
name: migrate-to-conceptor
description: Interactively migrate an existing repository from any SDD/memory tool (OpenSpec, Spec Kit, Google EGM, Gemini Conductor, GSD, BMAD, Kiro, Task Master, ADRs, CLAUDE.md, DECISIONS.md) or raw brownfield codebase into .conceptor/ safely with undo instructions.
---

# Migrate an existing project to Conceptor

Keep the migration calm, transparent, reversible, and low-cognitive-load. Never overwhelm the user with a 40-question audit or bulk-import old agent hallucinations as accepted truth.

## 1. Safety preflight and clean rollback point

1. Run `git --no-optional-locks -c core.fsmonitor=false status --porcelain --untracked-files=all` and `git ls-files -v`.
2. If the checkout has uncommitted edits or hidden index flags, help the user get to a clean recovery point (checkpoint commit or stash) before creating `.conceptor/`.
3. Once clean (with user confirmation), create a local safety tag:
   `git tag conceptor-pre-adopt-<YYYYMMDD-HHMMSS>`
   Explain how to undo adoption before writing. Compare with the tag and
   inspect untracked files and later edits. Reverse only adoption-owned
   changes. Preserve existing records, later decisions and unrelated work.
   If ownership overlaps, show the affected paths before removing anything.

## 2. Deep tool reconnaissance

1. Inspect the repository for existing SDD, memory, instruction, and tracker footprints:
   - **OpenSpec** (`openspec/`), **GitHub Spec Kit** (`.specify/`, `constitution.md`, `specs/`), **Google EGM** (`docs/designs/*.md`, `EGM.md` or `egm-bootstrap` directory contracts, `.egmignore`; ignore scratch `*_DRIFT_REPORT.md` and `concepts_brief.md` review outputs), **Google Gemini Conductor** (`conductor/product.md`, `conductor/tech-stack.md`, `conductor/tracks/`), **GSD** (`.planning/`), **BMAD** (`.bmad-core/`, `docs/prd.md`), **Kiro** (`.kiro/specs/`), **Task Master** (`.taskmaster/`), **ADRs** (`docs/adr/`), **instruction/decision logs** (`CLAUDE.md`, `AGENTS.md`, `DECISIONS.md`, `.cursor/rules/`), plus Git commit history.
2. Research the detected tool's actual artifact semantics (using local files and official docs when unfamiliar) so you understand which files hold product intent vs. temporary task checklists.
3. Confirm your assessment conversationally with the user in 3--5 lines.

## 3. Present a readable plan and ask permission for chat history

Before writing any `.conceptor/` files, present a short, scannable plan showing:
- Which artifacts map to `.conceptor/sources/`, `Concepts` (with `reopen_when` stack premises and `terms.ban`), `Lenses`, and `Patterns`.
- Which artifacts stay untouched where they belong (active task checklists stay in the user's tracker; formatting rules stay in linters).
- **Opt-in chat archaeology:** Ask explicit permission naming the exact external transcript directory (such as `~/.claude/projects` or `~/.codex/sessions`) before running:
  `node "<skill-dir>/../../bin/conceptor.mjs" extract-chat --source "<approved-dir>" --cwd "<repo-root>" --limit 60`
  Never read raw rollout `.jsonl` files directly or outside-repo paths without explicit user approval.

## 4. Apply the 3 anti-laundering provenance rules

Follow [the meaning store](../../references/meaning.md) and protect against fossilizing past agent drift:
1. **Git commit author != human authorship.** Specs, ADRs, and code committed under the user's Git identity may have been written by past agents. Promote claims to `status: accepted` only when backed by verbatim human words (user prompts, PR/issue comments, or explicit user confirmation in this chat). Agent-generated codebase contracts (such as `egm-bootstrap` `Interface / Invariants / Side Effects` sections) enter as `candidate` or `observed`, never `accepted` human decisions unless backed by verbatim user words.
2. **Blanket plan assent != mechanism lock-in.** Past `"looks good, implement this plan"` replies ratify the human's goal and tradeoffs, while keeping agent-invented internal topology as `candidate` or `observed`.
3. **Silent omission = suspected context rot.** If a later consolidated summary dropped specific numbers, exceptions, or negative constraints without an explicit human pivot trail, flag it as suspected rot rather than retiring the earlier rule.

## 5. ADHD-safe triage, validation, and handoff

- Auto-park all unverified inferences safely as `status: candidate` or `observed` (zero blocking authority, zero user nagging).
- Surface a compact **"Trees in the Highway / Contradictions"** summary and ask **at most 1--3 highest-impact contradictions per turn**, keeping a `You are here: <progress>` orientation line.
- Validate the finished store, inspect bloodline provenance, and show the XYZ-vs-ABC map:
  `node "<skill-dir>/../../bin/conceptor.mjs" check --graph --root <repo-root>`
  `node "<skill-dir>/../../bin/conceptor.mjs" xray --root <repo-root>`
  `node "<skill-dir>/../../bin/conceptor.mjs" horizon --root <repo-root>`
- Do not delete the user's old SDD folders unless they explicitly ask after verifying `.conceptor/`.
