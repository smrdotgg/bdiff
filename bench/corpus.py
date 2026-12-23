#!/usr/bin/env python3
"""Writes the generated benchmark inputs to bench/corpus. The same seed gives the same files."""
import os, random, sys
from pathlib import Path

OUT = Path(__file__).parent / "corpus"
WORDS = "alpha beta gamma delta request served cache miss hit retry timeout user session token shard replica commit".split()


def log_lines(n, r):
    t = 1_700_000_000
    for i in range(n):
        t += r.randrange(3)
        yield (f"{t} {r.choice(('INFO', 'INFO', 'INFO', 'WARN', 'DEBUG'))} worker-{r.randrange(64):02d} "
               f"{r.choice(WORDS)} {r.choice(WORDS)} id={r.getrandbits(40):010x} ms={r.randrange(900)}\n")


def write(name, lines):
    tmp = OUT / (name + ".tmp")
    with open(tmp, "w") as f: f.writelines(lines)
    os.replace(tmp, OUT / name)


def pair(name, a, b):
    write(name + ".old", a); write(name + ".new", b)


def main():
    OUT.mkdir(exist_ok=True)
    r = random.Random(7)
    big = list(log_lines(1_500_000, r))  # about 100 MB

    few = big.copy()
    for i in range(10): few[r.randrange(len(few))] = f"changed {i}\n"
    pair("few", big, few)

    spread = []
    for line in big:  # one line in a hundred changed, dropped or added
        k = r.randrange(300)
        if k == 0: continue
        if k == 1: spread.append(line[:-1] + " edited\n"); continue
        spread.append(line)
        if k == 2: spread.append(f"added {r.getrandbits(40):x}\n")
    write("spread.new", spread)
    if not (OUT / "spread.old").exists(): os.link(OUT / "few.old", OUT / "spread.old")

    # Nothing in common but the odd line.
    pair("unrelated", big[:300_000], log_lines(300_000, r))

    # Lines drawn from few distinct values: no line is unique, so nothing anchors the search.
    pair("repeats", (f"{r.randrange(40)}\n" for _ in range(60_000)), (f"{r.randrange(40)}\n" for _ in range(60_000)))

    # Blocks in a new order.
    blocks = [big[i:i + 200] for i in range(0, 200_000, 200)]
    moved = blocks.copy(); r.shuffle(moved)
    pair("moved", (l for b in blocks for l in b), (l for b in moved for l in b))

    # Half the lines rewritten, evenly mixed with lines that stay.
    dense = [l if r.random() < 0.5 else l[:-1] + "!\n" for l in big[:200_000]]
    pair("dense", big[:200_000], dense)


if __name__ == "__main__":
    sys.exit(main())
