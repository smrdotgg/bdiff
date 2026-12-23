#!/usr/bin/env python3
"""Checks that differences more than 4 GiB into a file come out right.

  tests/large.py [BDIFF] [--gib N]

Both files start with one line of zero bytes, which takes no disk space, and end with text that
differs. The diff must be the same as for the text alone after an empty line.
"""
import argparse, os, random, subprocess, sys, tempfile
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("bdiff", nargs="?", default=str(Path(__file__).parent.parent / "build/bdiff"))
    p.add_argument("--gib", type=float, default=5)
    o = p.parse_args()
    r = random.Random(1)
    old = [b"line %d\n" % r.randrange(1 << 40) for _ in range(200_000)]
    few = [l for l in old if r.random() > 1e-4]
    dense = [l if r.random() < 0.5 else b"new " + l for l in old]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for name, lines in ("old", old), ("few", few), ("dense", dense):
            (tmp / f"{name}.small").write_bytes(b"\n" + b"".join(lines))
            with open(tmp / f"{name}.large", "wb") as f:
                f.truncate(int(o.gib * (1 << 30)))
                f.seek(0, os.SEEK_END)
                f.write(b"\n" + b"".join(lines))
        for name in "few", "dense":
            diffs = []
            for size in "small", "large":
                cmd = [os.path.abspath(o.bdiff), "-aU0", "--label=old", "--label=new", tmp / f"old.{size}", tmp / f"{name}.{size}"]
                done = subprocess.run(cmd, capture_output=True)
                if done.returncode != 1 or done.stderr: sys.exit(f"{name} {size}: status {done.returncode} {done.stderr[:200]}")
                diffs.append(done.stdout)
            if diffs[0] != diffs[1]: sys.exit(f"{name}: the diff changes behind {o.gib} GiB")
            print(f"{name}: {len(diffs[1]):,} bytes of diff behind {o.gib} GiB")


if __name__ == "__main__":
    main()
