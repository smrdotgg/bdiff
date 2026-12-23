#!/usr/bin/env python3
"""Checks files that are large enough for several tasks to work on them.

  tests/parallel.py [BDIFF] [--rounds N] [--seed N] [--jobs N]

The output must be the same for any number of tasks, and GNU patch must rebuild the new file from it.
"""
import argparse, os, random, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def make_lines(r, size):
    """Lines of one of several kinds, about `size` bytes in all."""
    kind = r.randrange(5)
    lines, left = [], size
    while left > 0:
        n = r.randrange(1 << 40)
        if kind == 0: line = b"line %d\n" % n
        elif kind == 1: line = b"%s%d\n" % (b" " * (n % 40), n % 5000)
        elif kind == 2: line = b"\n" if n % 3 else b"}\n" if n % 5 else b"call(%d);\n" % (n % 100000)
        elif kind == 3: line = b"%x " % n * (n % 300) + b"\n"
        else: line = (b"\0" * (n % 3_000_000) if n % 4001 == 0 else b"text %d of this line\n" % (n % 900000))
        lines.append(line)
        left -= len(line)
    return lines


def edit(r, lines):
    """A copy with scattered edits, and perhaps with long stretches moved, dropped or repeated."""
    rate = r.choice([0, 1e-5, 1e-4, 1e-3, 1e-2, 0.3])
    new = []
    for line in lines:
        x = r.random()
        if x >= rate: new.append(line)
        elif x < rate / 3: new += [line, b"added %d\n" % r.randrange(1000)]
        elif x < rate * 2 / 3: new.append(b"changed " + line)
    for _ in range(r.choice([0, 0, 1, 2, 5])):
        at, to = r.randrange(len(new) + 1), r.randrange(len(new) + 1)
        count = r.randrange(len(new) // 5 + 1)
        part = new[at:at + count]
        how = r.randrange(3)
        if how < 2: del new[at:at + count]
        if how > 0: new[to:to] = part
    if r.randrange(4) == 0 and new: new[-1] = new[-1].rstrip(b"\n") or b"end"
    return new


def check(bdiff, seed, tmp):
    r = random.Random(seed)
    old, new, patched = (tmp / f"{seed}.{n}" for n in ("old", "new", "patched"))
    lines = make_lines(r, r.randrange(1_000_000, 9_000_000))
    changed = edit(r, lines)
    loose = r.randrange(4) == 0
    if loose: changed = [line.replace(b" ", b"   ") for line in changed]
    new.write_bytes(b"".join(changed))
    if r.randrange(4) == 0: lines[-1] = lines[-1].rstrip(b"\n") or b"end"
    old.write_bytes(b"".join(lines))
    options = ["-a", "--label=x", "--label=y", *r.choice([["-u"], ["-u"], ["-U0"], ["-u", "--patience"], ["-u", "--histogram"], []])]
    if loose: options.append("-w")
    try:
        outputs = []
        for tasks in 1, 3, 8:
            env = {**os.environ, "BLOOD_THREADS": str(tasks)}
            done = subprocess.run([bdiff, *options, old, new], capture_output=True, env=env)
            differ = bool(done.stdout) if loose else old.read_bytes() != new.read_bytes()
            if done.stderr or done.returncode != differ: return f"{seed} {options}: status {done.returncode} {done.stderr[:200]}"
            outputs.append(done.stdout)
        if outputs[0] != outputs[1] or outputs[0] != outputs[2]: return f"{seed} {options}: the output depends on the number of tasks"
        # GNU patch cannot apply every diff without context lines that repeats much.
        subprocess.run(["patch", "-s", "--binary", "-o", patched, old], input=outputs[0], capture_output=True)
        # Without white space, lines that are equal keep that of the old file, and so may the end of the last one.
        plain = lambda f: f.read_bytes().replace(b" ", b"").removesuffix(b"\n") if loose else f.read_bytes()
        if outputs[0] and plain(patched) != plain(new): return f"{seed} {options}: the patch does not rebuild the new file"
        return None
    finally:
        for f in old, new, patched: f.unlink(missing_ok=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("bdiff", nargs="?", default=str(Path(__file__).parent.parent / "build/bdiff"))
    p.add_argument("--rounds", type=int, default=60)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--jobs", type=int, default=2)
    o = p.parse_args()
    bdiff = os.path.abspath(o.bdiff)
    with tempfile.TemporaryDirectory(dir="/dev/shm" if os.path.isdir("/dev/shm") else None) as tmp, ThreadPoolExecutor(o.jobs) as pool:
        found = [e for e in pool.map(lambda i: check(bdiff, o.seed * 100_000 + i, Path(tmp)), range(o.rounds)) if e]
    for e in found[:10]: print(e)
    print(f"parallel: {o.rounds - len(found)}/{o.rounds} large files right with 1, 3 and 8 tasks")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
