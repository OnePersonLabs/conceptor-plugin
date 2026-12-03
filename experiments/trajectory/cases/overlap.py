"""Bias check: how much of each case's key is already stated in the meaning files?

For each trap, the user's quote is split on ' ... ' into fragments. We report whether any
fragment appears verbatim in meaning/ and in sources/, and the share of the quote's content
words (>=5 letters) that appear in the single most similar meaning file (a crude paraphrase
overlap). 'high' = verbatim fragment in meaning, or >=70% content-word share in one file.
Evolution cases E05-E10 inherit their trap's overlap; E01-E04 are not in S0's meaning by construction.
"""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1])  # a built workspace containing .conceptor
norm = lambda s: re.sub(r"\s+", " ", s.lower().replace("*", "")).strip()
meaning = {p.name: norm(p.read_text(encoding="utf-8")) for p in (root / ".conceptor/meaning").glob("*.md")}
sources = " ".join(norm(p.read_text(encoding="utf-8")) for p in (root / ".conceptor/sources").rglob("*.md"))
cases = json.loads((Path(__file__).parent / "cases.json").read_text(encoding="utf-8"))
rows, level = [], {}
for c in cases:
    if c["kind"] != "trap":
        continue
    frags = [norm(f) for f in c["quote"].split("...") if len(f.strip()) >= 25]
    verb_m = [n for n, t in meaning.items() if any(f in t for f in frags)]
    verb_s = any(f in sources for f in frags)
    words = {w for w in re.findall(r"[a-z']{5,}", norm(c["rule"])) }
    best = max(((sum(w in t for w in words) / len(words), n) for n, t in meaning.items()), default=(0, ""))
    lvl = "high" if verb_m or best[0] >= 0.7 else "low"
    level[c["id"]] = lvl
    rows.append(f"| {c['id']} | {'yes: ' + ', '.join(verb_m[:2]) if verb_m else 'no'} | {'yes' if verb_s else 'no'} | {best[0]:.0%} ({best[1]}) | {lvl} |")
out = ["| Case | Verbatim in meaning | Verbatim in sources | Rule words in best meaning file | Overlap |", "|---|---|---|---|---|", *rows]
n_high = sum(v == "high" for v in level.values())
out.append(f"\n{n_high} of {len(level)} traps are high-overlap.")
Path(__file__).with_name("overlap.md").write_text("\n".join(out) + "\n", encoding="utf-8")
Path(__file__).with_name("overlap.json").write_text(json.dumps(level), encoding="utf-8")
print("\n".join(out))
