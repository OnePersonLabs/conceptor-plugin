---
name: migrate-from-conceptor
description: Interactively migrate a project out of .conceptor/ to any other SDD/memory tool or plain Markdown (Spec Kit, OpenSpec, Gemini Conductor, ADRs, CLAUDE.md + DECISIONS.md) safely with temporary .conceptor-temp deactivation and 1-command undo.
---

# Migrate a project away from Conceptor

Zero lock-in. Help the user leave Conceptor cleanly without losing verbatim reasons, negative invariants, `reopen_when` stack assumptions, or unbuilt North-Star **XYZ** intent.

## 1. Ask target and establish a clean Git safety tag

1. Ask which tool or plain-text format the user wants to migrate to (for example Spec Kit, OpenSpec, Google Gemini Conductor, ADRs, or plain `CLAUDE.md` + `DECISIONS.md`).
2. Run `git --no-optional-locks -c core.fsmonitor=false status --porcelain --untracked-files=all` and `git ls-files -v`. Help the user commit or stash unrelated uncommitted work first so rollback is exact.
3. With user confirmation, create a local Git backup tag at `HEAD`:
   `git tag conceptor-pre-exit-<YYYYMMDD-HHMMSS>`
   and show the exact **1-command undo** up front:
   `git checkout conceptor-pre-exit-<YYYYMMDD-HHMMSS> -- .conceptor .gitignore && rm -rf .conceptor-temp`

## 2. Deep-dive both formats and present a readable exit plan

1. Read [the meaning store](../../references/meaning.md) and inspect the project's `.conceptor/` records.
2. Research the target tool's current official docs and file layout so the generated files are genuinely idiomatic for that tool.
3. Explain clearly that `.conceptor/` will be removed once the user approves the migrated files, and show a concise, non-brain-blasting plan of:
   - Which target files will be created or updated.
   - How verbatim reasons, `ban:` vocabulary rules, `reopen_when` stack premises, and unbuilt **XYZ** horizon items will be preserved in the target format.
   - How temporary deactivation works and how to undo at any point.

## 3. Temporarily deactivate Conceptor via `.conceptor-temp` + `.gitignore`

Once the user approves running the migration:
1. Move `.conceptor` to `.conceptor-temp` (on Windows, if an editor lock triggers `EPERM`/`EBUSY`, copy `.conceptor` to `.conceptor-temp`, verify file counts match, then remove `.conceptor`).
2. Append one marked line to `.gitignore`:
   `/.conceptor-temp/ # temporary migrate-from-conceptor exclusion`
   Because `.conceptor/` no longer exists at the repository root, Conceptor hooks and implicit skill matchers immediately treat the repo as non-Conceptor and stay completely out of the way (with zero hidden `.git/` sentinels that could break a rollback).
3. Read the entire meaning graph deterministically from `.conceptor-temp` during translation using:
   `node "<skill-dir>/../../bin/conceptor.mjs" horizon --root <repo-root> --conceptor-dir .conceptor-temp --json`
   `node "<skill-dir>/../../bin/conceptor.mjs" check --graph --root <repo-root> --conceptor-dir .conceptor-temp --json`

## 4. Translate, review together, and clean up only after sign-off

1. Generate the target tool's files and update any `CLAUDE.md` / `AGENTS.md` references.
2. **Review barrier:** Do NOT stage or commit the `.conceptor/` deletion and do NOT run `git clean` while iterating with the user.
3. Invite the user to inspect the generated files, test a prompt in their new setup, and iterate back and forth until satisfied.
4. Only after explicit user confirmation, offer to delete `.conceptor-temp/` and remove the temporary `/.conceptor-temp/` line from `.gitignore`, then report the clean final state ready for their commit.
