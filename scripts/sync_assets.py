"""
sync_assets.py — copy rendered images and exported GLBs into site/public/
and report asset sizes for portfolio QA.
"""
import os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "site", "public")

for sub in ("renders", "models"):
    src = os.path.join(ROOT, sub)
    dst = os.path.join(PUB, sub)
    if not os.path.exists(src):
        continue
    if os.path.exists(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    total = 0
    cnt = 0
    for dp, _, fns in os.walk(dst):
        for fn in fns:
            total += os.path.getsize(os.path.join(dp, fn))
            cnt += 1
    print(f"[sync] {sub}: {cnt} files, {total / (1024 * 1024):.2f} MB -> {dst}")
