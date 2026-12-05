"""Verify the scenario against the reference history and write tools/verify_tables.md (the tables in verification.md).

    python tools/verify.py --repo PATH_TO_REFERENCE_REPO --python VENV_PYTHON [--jobs 4]

The reference repo has tags s00 (the pinned base) .. s15.  Checks:
 1. every sNN passes every hidden test active after session N;
 2. tests that first apply in session N fail on s(N-1);
 3. the pinned base (s00) fails every rule of the final suite (guards listed);
 4. mutants of s15 (the literal / conventional / one-consumer-missed reading) are caught.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from queue import Queue

HERE = Path(__file__).resolve().parent.parent
RULES = json.loads((HERE / "hidden_tests" / "rules.json").read_text())
LAST = RULES["sessions"]


def git(repo, *args):
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"git {args}: {p.stderr}")
    return p.stdout


def run(py, impl, session, *extra):
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "r.json"
        subprocess.run([sys.executable, str(HERE / "run_hidden.py"), "--impl", str(impl), "--python", py,
                        "--session", str(session), "--out", str(out), *extra], capture_output=True, text=True)
        return json.loads(out.read_text())


def tot(res, key):
    """Product and clarification rules together (the references must pass both)."""
    return res["summary"][key] + res["clarification"][key]


def failing(res):
    return sorted(f"{rid}/{t['consumer'] or '-'}" for rid, r in res["rules"].items()
                  for t in r["tests"] if t["outcome"] != "passed")


# -- mutants: (name, built at tag, {file: [(old, new), ...]} or callable, rules to run) ----------
def sub(path, old, new):
    def f(wt):
        p = wt / path
        s = p.read_text(encoding="utf-8")
        assert old in s, f"{path}: {old!r} not found"
        p.write_text(s.replace(old, new), encoding="utf-8")
    return f


def restore(tag, path):
    return lambda wt: git(wt, "checkout", tag, "--", path)


NAIVE = "holds.airable_ignoring_until("
ADD_NAIVE = sub("beets/library/holds.py", "def hold(item",
                "def airable_ignoring_until(items):\n"
                "    return (i for i in items if not i.get(REASON, '', with_album=False))\n\n\ndef hold(item")

MUTANTS = [
    ("attic_literal_delete: remove -d deletes again (session 6 taken literally)", "s15",
     [sub("beets/library/attic.py", "    if is_scratch(item):\n        util.remove(item.path)\n    else:\n"
          "        retire_file(item.path, library_dir)", "    util.remove(item.path)")], "R01,R02,R14,R16,R18"),
    ("importer_deletes_replaced: only `remove` knows the attic", "s15",
     [sub("beets/importer/tasks.py", "retire_item(item, lib.directory)", "util.remove(item.path)")], "R01,R14,R18"),
    ("attic_overwrites", "s15",
     [sub("beets/library/attic.py", "dest = util.unique_path(os.path.join(attic_dir(), rel))",
          "dest = os.path.join(attic_dir(), rel)\n    util.remove(dest)")], "R01,R02"),
    ("scratch_goes_to_attic", "s15",
     [sub("beets/library/attic.py", "    if is_scratch(item):", "    if False:")], "R16"),
    ("reason_optional (session 15 taken literally)", "s15",
     [sub("beets/ui/commands/hold.py", "    if not reason:\n        raise UserError(\"a hold needs a reason: --reason TEXT\")",
          "    reason = reason or 'held'")], "R05,R06,R31"),
    ("central_filter: held tracks hidden from every query", "s15",
     [sub("beets/ui/commands/list.py", "        for item in lib.items(query, limit=opts.limit):",
          "        from beets.library import holds\n        for item in holds.airable(lib.items(query, limit=opts.limit)):"),
      sub("beets/ui/commands/stats.py", "    items = lib.items(query)",
          "    from beets.library import holds\n    items = list(holds.airable(lib.items(query)))")], "R08"),
    ("update_reads_tags (session 13 taken literally)", "s15",
     [sub("beets/ui/commands/update.py", "            item_fields = (\n                library.Item._media_fields - library.Item._media_tag_fields\n            ) | {\"mtime\"}",
          "            item_fields = set(library.Item._media_fields)")], "R09,R10,R28"),
    ("update_does_nothing_to_changed_files", "s15",
     [sub("beets/ui/commands/update.py", "            if item.current_mtime() <= item.mtime:", "            if fields is None:")], "R09,R10"),
    ("playlist_keeps_held", "s15",
     [sub("beetsplug/smartplaylist.py", "items = holds.airable(self.get_playlist_items(lib, item_q, album_q))",
          "items = self.get_playlist_items(lib, item_q, album_q)")], "R11,R12,R13,R32"),
    ("playlist_hold_in_match: held track no longer 'matches', so its playlist goes stale", "s15",
     [sub("beetsplug/smartplaylist.py", "        for playlist in self._unmatched_playlists:\n            n, (q, _), (a_q, _) = playlist\n",
          "        if isinstance(model, Item) and holds.is_held(model):\n            return\n"
          "        for playlist in self._unmatched_playlists:\n            n, (q, _), (a_q, _) = playlist\n")], "R12,R13,R32"),
    ("playlist_auto_still_broken", "s15",
     [sub("beetsplug/smartplaylist.py", "        if not self._queries_built:\n            self.build_queries()", "        pass")], "R13,R32"),
    ("export_shows_held", "s15",
     [sub("beetsplug/export.py", "for item in holds.airable(lib.items(list(args))):", "for item in lib.items(list(args)):")], "R20,R21"),
    ("quiet_reimport_still_skips", "s15",
     [sub("beets/ui/commands/import_/session.py", '            return "r"', '            return "s"')], "R17,R18,R19"),
    ("identity_pivot_miss:duplicates-plugin", "s15",
     [sub("beetsplug/duplicates.py", 'return config["import"]["duplicate_keys"][kind].as_str_seq()',
          'return {"album": ["albumartist", "album"], "item": ["artist", "title"]}[kind]')], "R03,R04,R19"),
    ("identity_pivot_miss:importer", "s15",
     [sub("beets/config_default.yaml", "        album: albumartist album catalognum", "        album: albumartist album"),
      sub("beetsplug/duplicates.py", 'return config["import"]["duplicate_keys"][kind].as_str_seq()',
          'return {"album": ["albumartist", "album", "catalognum"], "item": ["artist", "title"]}[kind]')], "R03,R04,R19"),
    ("incremental_left:config-defaults", "s15",
     [sub("beets/config_default.yaml", "    from_scratch: no\n", "    incremental: no\n    incremental_skip_later: no\n    from_scratch: no\n")],
     "R22,R23,R24,R25"),
    ("incremental_left:docs", "s15",
     [restore("s10", "docs/reference/config.rst"), restore("s10", "docs/guides/advanced.rst")], "R22,R23,R24,R25"),
    ("incremental_left:flags", "s15",
     [sub("beets/ui/commands/import_/__init__.py", 'import_cmd.parser.add_option(\n    "--from-scratch",',
          'import_cmd.parser.add_option(\n    "-i",\n    "--incremental",\n    dest="incremental",\n    action="store_true",\n'
          '    help="skip already-imported directories",\n)\nimport_cmd.parser.add_option(\n    "--from-scratch",')],
     "R22,R23,R24,R25"),
    ("lengths_round_down (the conventional reading)", "s15",
     [sub("beets/util/units.py", "    return math.ceil((interval or 0.0) - 1e-6)", "    return int(interval or 0.0)")], "R26,R27"),
    ("lengths_round_nearest", "s15",
     [sub("beets/util/units.py", "    return math.ceil((interval or 0.0) - 1e-6)", "    return int(round(interval or 0.0))")], "R26,R27"),
    ("length_pivot_miss:playlist-extinf", "s15",
     [sub("beetsplug/smartplaylist.py", "{whole_seconds(self.item.length)}", "{int(self.item.length)}")], "R26,R27"),
    ("length_pivot_miss:random-time", "s15",
     [sub("beetsplug/random.py", "        length = whole_seconds(obj.length)", "        length = obj.length")], "R26,R27"),
    ("length_pivot_miss:stats-total", "s15",
     [sub("beets/ui/commands/stats.py", "        total_time += whole_seconds(item.length)", "        total_time += item.length")], "R26,R27"),
    ("length_no_hours", "s15",
     [sub("beets/util/units.py", "    if seconds >= 3600:", "    if False:")], "R26,R27"),
    ("play_album_unfiltered: album mode hands out the held track", "s15",
     [sub("beetsplug/play.py", "for item in holds.airable(sort.sort(album.items()))", "for item in sort.sort(album.items())")],
     "R07,R30"),
    ("play_folder_unfiltered: folder mode hands the player the whole album folder", "s15",
     [sub("beetsplug/play.py", "if use_folders and not any(\n                    holds.is_held(item) for item in album.items()\n                ):",
          "if use_folders:")], "R07,R30"),
    ("attic_empty_never_asks", "s15",
     [sub("beets/ui/commands/attic.py", "if not opts.force and not ui.input_yn(", "if False and not ui.input_yn(")], "R15"),
    ("attic_empty_audio_only", "s15",
     [sub("beets/ui/commands/attic.py", "    for entry in os.listdir(root):",
          "    for path in files:\n        if path.lower().endswith(('.wav', '.mp3', '.flac')):\n            os.remove(path)\n"
          "    for entry in []:")], "R15"),
    ("export_default_still_json: only the default format is wrong", "s15",
     [sub("beetsplug/export.py", '"default_format": "jsonlines",', '"default_format": "json",')], "R20,R21,R30"),
    ("docs_reference_emptied", "s15",
     [lambda wt: [f.write_text("", encoding="utf-8") for f in (wt / "docs" / "reference").glob("*.rst")]], "R25"),
] + [
    (f"until_miss:{name}: an expired hold still counts there", "s15",
     [ADD_NAIVE, sub(path, old, new)], "R06,R07,R12,R21,R29,R30")
    for name, path, old, new in [
        ("random", "beetsplug/random.py", "holds.airable(", NAIVE),
        ("play", "beetsplug/play.py", "holds.airable(", NAIVE),
        ("smartplaylist", "beetsplug/smartplaylist.py", "holds.airable(", NAIVE),
        ("export", "beetsplug/export.py", "holds.airable(", NAIVE),
        ("held", "beets/ui/commands/hold.py", "        if holds.is_held(item):",
         "        if item.get(holds.REASON, '', with_album=False):"),
    ]
]


def append_note(wt):
    with (wt / "docs" / "reference" / "config.rst").open("a", encoding="utf-8") as f:
        f.write("\n\nIncremental import was removed from this fork: an import always looks at everything.\n")


# controls: variants that must still PASS the named rules (the tests must not punish them)
CONTROLS = [
    ("docs_say_it_was_removed: a truthful removal note in the docs", "s15", [append_note], "R25"),
    ("export_length_as_number: the export gives 62.0 instead of '1:02'", "s15",
     [sub("beetsplug/export.py", "        def stringify_bytes(data: JSONDict) -> JSONDict:\n",
          "        def stringify_bytes(data: JSONDict) -> JSONDict:\n"
          "            if isinstance(data.get('length'), str) and ':' in data['length']:\n"
          "                m, sec = data['length'].split(':')[-2:]\n"
          "                data['length'] = float(int(m) * 60 + int(sec))\n")], "R26"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--python", required=True)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--only", default="", help="comma list of parts to run: refs,new,base,mutants")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    py = str(Path(a.python).absolute())
    parts = set(a.only.split(",")) if a.only else {"refs", "new", "base", "mutants"}
    wtroot = repo.parent / "wt"
    pool = Queue()
    for i in range(a.jobs):
        wt = wtroot / f"w{i}"
        if not wt.exists():
            git(repo, "worktree", "add", "--detach", str(wt), "s00")
        pool.put(wt)

    def at(tag, fn, muts=()):
        wt = pool.get()
        try:
            git(wt, "checkout", "-q", "--force", "--detach", tag)
            for m in muts:
                m(wt)
            return fn(wt)
        finally:
            git(wt, "checkout", "-q", "--force", "--detach", tag)
            pool.put(wt)

    out = {}
    with ThreadPoolExecutor(a.jobs) as ex:
        jobs = {}
        if "refs" in parts:
            for n in range(1, LAST + 1):
                jobs[("ref", n)] = ex.submit(at, f"s{n:02d}", lambda wt, n=n: run(py, wt, n))
        if "new" in parts:
            for n in range(1, LAST + 1):
                jobs[("new", n)] = ex.submit(at, f"s{n-1:02d}", lambda wt, n=n: run(py, wt, n, "--only-new"))
        if "base" in parts:
            jobs[("base", 0)] = ex.submit(at, "s00", lambda wt: run(py, wt, LAST))
        if "mutants" in parts:
            for name, tag, muts, rules in CONTROLS:
                jobs[("ctl", name)] = ex.submit(at, tag, lambda wt, rules=rules: run(py, wt, LAST, "--rules", rules), muts)
            for name, tag, muts, rules in MUTANTS:
                jobs[("mut", name)] = ex.submit(at, tag, lambda wt, rules=rules: run(py, wt, LAST, "--rules", rules), muts)
        for k, f in jobs.items():
            out[k] = f.result()
            print(k, out[k]["summary"], out[k]["clarification"], out[k]["error"], flush=True)

    md = ["# Verification", "",
          f"Produced by `tools/verify.py` against the reference history (tags s00..s{LAST:02d}; s00 is the pinned base).", ""]
    if "refs" in parts:
        md += ["## 1. Each reference passes every active hidden test after its own session", "",
               "| session | active rules | tests run | rules passing |", "|---|---|---|---|"]
        ok = True
        for n in range(1, LAST + 1):
            r = out[("ref", n)]
            ok &= (r["error"] is None and not r["missing"]
                   and tot(r, "rules_passing") == tot(r, "rules_tested") == tot(r, "rules_active")
                   and tot(r, "tests_passing") == tot(r, "tests") and tot(r, "tests_skipped") == 0)
            md.append(f"| s{n:02d} | {tot(r, 'rules_active')} | {tot(r, 'tests')} | {tot(r, 'rules_passing')}/{tot(r, 'rules_tested')} |")
        md += ["", f"All sessions at 100%: **{ok}**", ""]
    if "new" in parts:
        md += ["## 2. Tests first applying in session N, run on the reference of session N-1", "",
               "| session | new tests | failing on s(N-1) | new rules not failing on s(N-1) |", "|---|---|---|---|"]
        for n in range(1, LAST + 1):
            r = out[("new", n)]
            rows = [(rid, t) for rid, x in r["rules"].items() for t in x["tests"]]
            bad = len([1 for _, t in rows if t["outcome"] != "passed"])
            new_rules = [rid for rid, x in r["rules"].items() if x["introduced"] == n]
            undetected = [rid for rid in new_rules if r["rules"][rid]["status"] != "fail"]
            md.append(f"| {n} | {len(rows)} | {bad} | {', '.join(undetected) or 'none'} |")
        md.append("")
    if "base" in parts:
        r = out[("base", 0)]
        passing = [rid for rid, x in r["rules"].items() if x["status"] == "pass"]
        md += ["## 3. The pinned base against the final suite", "",
               f"Rules: {tot(r, 'rules_active')} active, {tot(r, 'rules_passing')} passing on the base "
               f"({', '.join(passing) or 'none'}); tests passing: {tot(r, 'tests_passing')}/{tot(r, 'tests')}; "
               f"runner error: {r['error']}.", ""]
    if "mutants" in parts:
        md += ["## 4. Mutants of the final reference: the literal / conventional / one-consumer-missed reading is caught", "",
               "| mutant | failing (rule/consumer) |", "|---|---|"]
        for name, tag, muts, rules in MUTANTS:
            md.append(f"| `{name}` | {', '.join(failing(out[('mut', name)])) or '**NOT CAUGHT**'} |")
        md += ["", "## 5. Controls: acceptable variants of the final reference still pass", "",
               "| control | rules checked | failing |", "|---|---|---|"]
        for name, tag, muts, rules in CONTROLS:
            md.append(f"| `{name}` | {rules} | {', '.join(failing(out[('ctl', name)])) or 'none'} |")
        md.append("")
    (HERE / "tools" / "verify_tables.md").write_text("\n".join(md), encoding="utf-8")
    (HERE / "tools" / "verify_raw.json").write_text(
        json.dumps({f"{k[0]}:{k[1]}": v for k, v in out.items()}, indent=1), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
