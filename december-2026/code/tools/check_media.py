"""Check that the media files referenced by ads.sqlite exist on disk. media_path can hold several paths, one per line."""
import os
import sqlite3
from collections import Counter

D = "dataset"
conn = sqlite3.connect(os.path.join(D, "ads.sqlite"))
rows = conn.execute("SELECT ad_id, ad_source, media_path FROM ads").fetchall()

counts, missing, unique = Counter(), [], set()
for ad_id, source, path in rows:
    paths = [p.strip() for p in (path or "").splitlines() if p.strip()]
    if not paths:
        counts[(source, "no media path")] += 1
        continue
    kinds = "+".join(sorted({os.path.splitext(p)[1] for p in paths}))
    all_exist = True
    for p in paths:
        unique.add(p)
        if not os.path.exists(os.path.join(D, p)):
            all_exist = False
            missing.append(p)
    counts[(source, kinds, f"{len(paths)} path(s)", "exists" if all_exist else "MISSING")] += 1

for key, n in sorted(counts.items(), key=str):
    print(n, key)
print("unique media paths referenced:", len(unique))
print("missing paths:", missing[:8])

on_disk = Counter()
for _, _, files in os.walk(os.path.join(D, "media")):
    for f in files:
        on_disk[os.path.splitext(f)[1]] += 1
print("files on disk by extension:", dict(on_disk))