#!/usr/bin/env python3
"""Checks files of odd shapes: lines of very uneven lengths, blocks that repeat, and long runs of one line.

  tests/shapes.py [BDIFF] [--rounds N] [--seed N] [--jobs N]

bdiff must not stop with an error, must write the same with one task and with four, and its unified
diffs must rebuild the new file.
"""
import argparse, os, random, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

UNIFIED = [["-u"], ["-U0"], ["-U1"], ["-U7"], ["-u", "--patience"], ["-u", "--histogram"]]
OTHERS = [[], ["-c"], ["-y"], ["-n"], ["-u", "-w"], ["-u", "-b"], ["-U5", "-i"], ["-c", "-B"], ["-u", "-E"], ["-u", "-t"], ["-y", "-W", "40", "-w"],
          ["-DX"], ["-u", "-p"], ["-q"], ["-u", "-I", "x"], ["-U2", "-w", "-B"], ["-u", "--color=always"], ["-u", "--strip-trailing-cr"]]


def make_pool(r):
    """Lines to choose from. Most are short and a few are very long."""
    letters = r.choice([b"x", b"xy", b"\0a", b"ab \t", b"\r\x08a", bytes(range(256)).replace(b"\n", b"")])
    longest = r.choice([3, 30, 3000, 60000])
    pool = []
    for _ in range(r.choice([1, 2, 3, 8, 50, 1000])):
        n = int(min(r.paretovariate(r.choice([0.3, 0.6, 1.2])) - 1, longest))
        pool.append((bytes(r.choice(letters) for _ in range(min(n, 40))) * (n // 40 + 1))[:n] + b"\n")
    return pool


def make_lines(r, size):
    pool, lines, left = make_pool(r), [], size
    while left > 0:
        kind = r.randrange(7)
        if kind == 0: part = [r.choice(pool)] * r.randrange(1, 200)
        elif kind == 1: part = [r.choice(pool) for _ in range(r.randrange(1, 12))] * r.randrange(1, 40)
        elif kind == 2: part = [r.choice(pool) for _ in range(r.randrange(1, 100))]
        elif kind == 3: part = [b"%d\n" % r.randrange(10 ** r.randrange(1, 9)) for _ in range(r.randrange(1, 100))]
        elif kind == 4: part = [r.choice([b"a", b"yz"]) * int(min(r.paretovariate(0.5) * 50, max(size // 2, 60))) + b"\n"]
        elif kind == 5: part = [b"\n"] * r.randrange(1, 90)
        else: part = lines[-r.randrange(1, 300):]
        lines += part
        left -= sum(map(len, part))
    return lines


def edit(r, lines):
    new = list(lines)
    for _ in range(r.choice([0, 1, 1, 2, 3, 8, 40])):
        at, count, kind = r.randrange(len(new) + 1), r.choice([0, 1, 1, 2, 20, 200]), r.randrange(4)
        if kind == 0: del new[at:at + count]
        elif kind == 1: new[at:at] = make_lines(r, r.randrange(1, 60))
        elif kind == 2: new[at:at + count] = make_lines(r, r.randrange(1, 60))
        else:
            part = new[at:at + count]
            del new[at:at + count]
            to = r.randrange(len(new) + 1)
            new[to:to] = part
    return new


def split(d):
    """Lines that end at a newline only."""
    lines = [line + b"\n" for line in d.split(b"\n")]
    lines[-1] = lines[-1][:-1]
    return lines if lines[-1] else lines[:-1]


def rebuild(old, diff):
    """The new file. GNU patch takes some diffs without context for ambiguous, so this follows the line numbers."""
    old, lines, new, at, i = split(old), split(diff), [], 0, 2
    while i < len(lines):
        gone, added = ([int(n) for n in (part[1:] + b",1").split(b",")[:2]] for part in lines[i].split()[1:3])
        start = gone[0] - 1 if gone[1] else gone[0]
        new += old[at:start]
        at, i = start, i + 1
        assert len(new) == (added[0] - 1 if added[1] else added[0]), "a hunk starts at another line"
        while gone[1] or added[1]:
            sign, text = lines[i][:1], lines[i][1:]
            i += 1
            if i < len(lines) and lines[i][:1] == b"\\": text, i = text[:-1], i + 1
            if sign != b"+":
                assert old[at] == text, "an old line is not in the file"
                at, gone[1] = at + 1, gone[1] - 1
            if sign != b"-":
                new.append(text)
                added[1] -= 1
    return b"".join(new + old[at:])


def check(work):
    bdiff, seed = work
    r = random.Random(seed)
    lines = make_lines(r, int(10 ** r.uniform(0.5, r.choice([3, 4, 5, 6.2]))))
    old, new = b"".join(lines), b"".join(edit(r, lines) if r.random() < 0.93 else make_lines(r, 3000))
    if r.random() < 0.15: old = old[:-1]
    if r.random() < 0.15: new = new[:-1]
    with tempfile.TemporaryDirectory(dir="/dev/shm" if os.path.isdir("/dev/shm") else None) as tmp:
        Path(tmp, "old").write_bytes(old); Path(tmp, "new").write_bytes(new)
        for options in r.sample(UNIFIED, 2) + [r.choice(OTHERS)]:
            outputs = []
            for tasks in "1", "4":
                done = subprocess.run([bdiff, "-a", *options, "old", "new"], cwd=tmp, capture_output=True, env={**os.environ, "BLOOD_THREADS": tasks})
                if done.returncode not in (0, 1) or done.stderr: return f"{seed} {options}: status {done.returncode} {done.stderr[:200]}"
                outputs.append(done.stdout)
            if outputs[0] != outputs[1]: return f"{seed} {options}: the output depends on the number of tasks"
            if options not in UNIFIED: continue
            try:
                if (rebuild(old, outputs[0]) if outputs[0] else old) != new: return f"{seed} {options}: the diff does not rebuild the new file"
            except (AssertionError, IndexError, ValueError) as e:
                return f"{seed} {options}: {e!r}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("bdiff", nargs="?", default=str(Path(__file__).parent.parent / "build/bdiff"))
    p.add_argument("--rounds", type=int, default=3000)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--jobs", type=int, default=3)
    o = p.parse_args()
    work = [(os.path.abspath(o.bdiff), o.seed * 1_000_000 + i) for i in range(o.rounds)]
    with ProcessPoolExecutor(o.jobs) as pool: found = [e for e in pool.map(check, work, chunksize=20) if e]
    for e in found[:10]: print(e)
    print(f"shapes: {o.rounds - len(found)}/{o.rounds} pairs of odd files right with 1 and 4 tasks")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
