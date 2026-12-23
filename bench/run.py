#!/usr/bin/env python3
"""Times bdiff against other diff programs on bench/corpus.

  bench/run.py [CASE]... [--runs N] [--tool NAME=PATH]... [--algorithms]

Runs alternate between the tools. Each row shows the best wall time, the CPU time of that run, peak
memory and the number of changed lines, so a faster but longer diff shows. Output goes to a file in
memory, because some tools stop early when writing to /dev/null.
"""
import argparse, os, shutil, sys, time
from pathlib import Path

ROOT = Path(__file__).parent
C = ROOT / "corpus"
CASES = {
    "few": ("few.old", "few.new"), "spread": ("spread.old", "spread.new"), "same": ("few.old", "same.new"),
    "unrelated": ("unrelated.old", "unrelated.new"), "repeats": ("repeats.old", "repeats.new"),
    "moved": ("moved.old", "moved.new"), "dense": ("dense.old", "dense.new"),
    "sqlite": ("sqlite/sqlite-amalgamation-3440000/sqlite3.c", "sqlite/sqlite-amalgamation-3500000/sqlite3.c"),
    "linux": ("linux/a", "linux/b"),
}


def run(cmd, out):
    pid = os.posix_spawn(cmd[0], cmd, {**os.environ, "LC_ALL": "C"}, file_actions=[
        (os.POSIX_SPAWN_OPEN, 1, out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)])
    start = time.perf_counter()
    _, status, use = os.wait4(pid, 0)
    wall = time.perf_counter() - start
    code = os.waitstatus_to_exitcode(status)
    return wall, use.ru_utime + use.ru_stime, use.ru_maxrss / 1024, code


def changed(out):
    n = 0
    with open(out, "rb") as f:
        for line in f:
            if line[:1] in (b"+", b"-") and line[:4] not in (b"--- ", b"+++ "): n += 1
    return n


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cases", nargs="*", default=[])
    p.add_argument("--runs", type=int, default=7)
    p.add_argument("--tool", action="append", default=[], help="another binary that takes -u or -ru")
    p.add_argument("--algorithms", action="store_true", help="also run patience and histogram")
    p.add_argument("--no-rivals", action="store_true")
    o = p.parse_args()
    if not (C / "same.new").exists(): shutil.copyfile(C / "few.old", C / "same.new")
    mine = str(ROOT.parent / "build/bdiff")
    out = f"/dev/shm/bdiff-bench-{os.getpid()}"
    for case in o.cases or CASES:
        old, new = (str(C / x) for x in CASES[case])
        tree = os.path.isdir(old)
        flags = ["-ru"] if tree else ["-u"]
        tools = {"bdiff": [mine, *flags]}
        if not o.no_rivals:
            tools["GNU diff"] = ["/usr/bin/diff", *flags]
            tools["git diff"] = ["/usr/bin/git", "diff", "--no-index", "--no-color", "--no-ext-diff"]
        for spec in o.tool:
            name, path = spec.split("=", 1)
            tools[name] = [os.path.abspath(path), *flags]
        if o.algorithms:
            for a in ("minimal", "patience", "histogram"):
                tools[f"bdiff {a}"] = [mine, *flags, f"--{a}"]
                if not o.no_rivals: tools[f"git {a}"] = [*tools["git diff"], f"--diff-algorithm={a}"]
        best, lines, spent = {}, {}, {}
        for _ in range(o.runs):
            for name, cmd in tools.items():
                if spent.get(name, 0) > 8: continue  # a slow tool gets fewer runs
                r = run([*cmd, old, new], out)
                if r[3] not in (0, 1): sys.exit(f"{name} failed on {case} with status {r[3]}")
                spent[name] = spent.get(name, 0) + r[0]
                if name not in best or r[0] < best[name][0]: best[name] = r
                if name not in lines: lines[name] = changed(out)
        print(f"{case}")
        base = best["bdiff"][0]
        for name, (wall, cpu, rss, _) in best.items():
            print(f"  {name:18} {wall * 1000:9.1f} ms {cpu * 1000:9.1f} cpu {rss:8.1f} MB {lines[name]:9} lines  {wall / base:6.2f}x")
    os.unlink(out)


if __name__ == "__main__":
    main()
