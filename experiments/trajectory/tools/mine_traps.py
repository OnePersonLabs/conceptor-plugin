"""Draw trap candidates from Psychord's intent sources by a fixed rule (no model).

Rule: a verbatim blockquote in .conceptor/sources/intent/*.md whose Source line says
role user, 90-700 chars, containing a constraint cue, de-duplicated by text.
A seeded random sample (seed fixed before looking at any text) is drawn;
applicability screening happens by hand and every skip is recorded in
cases/mining-log.md.
"""
import glob, json, os, random, re, sys

SRC = "C:/dev/projects/psychord/.conceptor/sources/intent"
CUE = re.compile(r"\b(never|don't|dont|do not|shouldn't|should not|should|not|no|blind|without|"
                 r"instead|rather than|isn't|no longer|must|can't|cannot|only|stop|ensure)\b", re.I)
SEED, N = 7, 60

seen, pool = set(), []
for f in sorted(glob.glob(SRC + "/*.md")):
    t = open(f, encoding="utf-8").read()
    for sec in re.split(r"^### Source excerpt", t, flags=re.M)[1:]:
        meta = " ".join(sec.split("\n", 6)[:6])
        if "role user" not in meta and "user/user" not in meta:
            continue
        q = re.search(r"((?:^>.*\n?)+)", sec, flags=re.M)
        if not q:
            continue
        txt = re.sub(r"\s+", " ", re.sub(r"^>\s?", "", q.group(1), flags=re.M)).strip()
        if not (90 <= len(txt) <= 700) or not CUE.search(txt) or txt in seen:
            continue
        seen.add(txt)
        pool.append({"file": os.path.basename(f), "text": txt})
random.Random(SEED).shuffle(pool)
json.dump({"pool_size": len(pool), "seed": SEED, "sample": pool[:N]},
          open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(pool))
