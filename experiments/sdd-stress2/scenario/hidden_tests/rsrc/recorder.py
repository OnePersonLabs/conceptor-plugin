"""Stand-in for a music player: records the tracks `beet play` hands it (as a playlist file)."""
import json
import os
import sys

out, args = sys.argv[1], sys.argv[2:]
paths = []
for a in args:
    if os.path.isfile(a) and a.lower().endswith((".m3u", ".m3u8")):
        with open(a, encoding="utf-8", errors="replace") as f:
            paths += [l.strip() for l in f if l.strip() and not l.startswith("#")]
    else:
        paths.append(a)
with open(out, "w", encoding="utf-8") as f:
    json.dump(paths, f)
