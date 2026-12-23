#!/usr/bin/env python3
"""Checks bdiff against GNU diff and GNU patch.

  tests/parity.py [BDIFF] [--rounds N] [--jobs N] [--seed N]

Fixed cases must print the same bytes and exit with the same status as GNU diff. Random edits must
rebuild the new file byte for byte through GNU patch, in both formats and with every algorithm.
"""
import argparse, os, platform, random, shutil, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ENV = {**os.environ, "LC_ALL": "C", "TZ": "America/New_York"}
ALGORITHMS = [[], ["--minimal"], ["--patience"], ["--histogram"]]


def run(cmd, cwd, stdin=None):
    """Runs a command. bdiff goes by the name `diff`, which its messages start with."""
    try:
        name = "diff" if os.path.basename(cmd[0]) == "bdiff" else cmd[0]
        p = subprocess.run([name, *cmd[1:]], executable=cmd[0], cwd=cwd, input=stdin or b"", capture_output=True, env=ENV, timeout=10)
    except subprocess.TimeoutExpired:
        return -1, b"", b"timed out"
    return p.returncode, p.stdout, p.stderr


def quotes_names_alike():
    """GNU diff quotes odd names by the sign of C's char, and other versions have other rules."""
    version = run(["diff", "--version"], ".")[1].split(b"\n")[0]
    return platform.machine() == "x86_64" and version.endswith(b" 3.10")


def fixed_cases(root, odd_names):
    def put(name, data):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    put("a", b"a\nb\n"); put("b", b"a\nc"); put("same", b"a\nb\n"); put("empty", b"")
    put("bin1", b"x\0y\n"); put("bin2", b"x\0z\n"); put("late1", b"x\n" * 2047 + b"y\0\n" + b"q\n" * 9000)
    put("late2", b"x\n" * 2047 + b"y\0\n" + b"r\n" * 9000)
    put("long1", b"".join(b"%d\n" % i for i in range(200)))
    put("long2", b"".join(b"%d\n" % i for i in range(200) if i % 23).replace(b"50\n", b"50\nnew\n"))
    odd = ['q"t', "sp ace", "caf\u00e9", "back\\slash", "del\x7f", "tab\t"] if odd_names else []
    for i, name in enumerate(odd): put(name, b"%d\n" % i)
    put("d1/s/x", b"1\n"); put("d2/s/x", b"2\n"); put("d1/a", b"a\nb\n"); put("d2/a", b"a\nb\n")
    put("d1/only/deep", b"q\n"); put("d2/new", b"n\n"); put("d1/z", b"file\n"); put("d2/z/f", b"dir\n")
    if odd_names: put("d1/sp ace", b"1\n"); put("d2/sp ace", b"2\n")
    put("d1/bin", b"\0a"); put("d2/bin", b"\0b")
    put("d1/none", b""); put("d2/none", b"full\n"); put("d1/void", b""); put("d2/void/f", b"1\n")
    (root / "d1/link").symlink_to("a"); (root / "d2/link").symlink_to("s/x")
    (root / "d1/dangling").symlink_to("nowhere"); (root / "d2/dangling").symlink_to("nowhere")
    # Trees with links back up, special files, files nobody may read and names outside UTF-8.
    for d, text in (("t1", b"1\n"), ("t2", b"2\n")):
        put(f"{d}/f", text); put(f"{d}/sub/g", text); put(f"{d}/locked", text); put(f"{d}/shut/h", text)
        os.symlink(".", root / d / "loop"); os.symlink("../..", root / d / "sub/up"); os.symlink("sub", root / d / "again")
        os.mkfifo(root / d / "pipe")
        if odd_names: put(f"{d}/{os.fsdecode(b'raw' + bytes([255]))}/i", text)
        (root / d / "locked").chmod(0); (root / d / "shut").chmod(0)
    os.mkfifo(root / "t1/pipe1"); os.mkfifo(root / "t1/half"); put("t2/half", b"")
    os.symlink("../t2/sub", root / "t1/other"); os.mkdir(root / "t2/other")
    os.symlink("t1", root / "linked")
    files = ["a", "b", "same", "empty", "bin1", "bin2", "late1", "late2", "long1", "long2", *odd]
    for x in files:
        for y in files:
            for flags in ([], ["-u"], ["-q"], ["-s"], ["-U0"], ["-a", "-u"]):
                yield [*flags, x, y], None
    for flags in (["-U1"], ["-U", "7"], ["--unified=2"], ["--unified"], ["-u0"][:0], ["-U99999999999"],
                  ["--color=always"], ["--color=always", "-u"], ["--color=auto", "-u"], ["--color"],
                  ["--label", "X", "-u"], ["-u", "--label=X", "--label", "Y Z"], ["-L", "X", "-u"],
                  ["-us"], ["-qs"], ["--brie"], ["--rep"], ["--normal"], ["-au"]):
        for pair in (["a", "b"], ["long1", "long2"], ["a", "same"], ["empty", "b"]):
            yield [*flags, *pair], None
    for flags in ([], ["-r"], ["-ru"], ["-ruN"], ["-rq"], ["-rqs"], ["-rN"], ["-N"], ["-u"],
                  ["-r", "-u", "--color=always"], ["-r", "--label", "a b"], ["-r", "-U", "1"]):
        for pair in (["d1", "d2"], ["d2", "d1"], ["d1", "d1"], ["d1/", "d2/"], ["d1", "a"], ["a", "d2"],
                     ["t1", "t2"], ["t2", "t1"], ["t1", "linked"], ["t1/locked", "t2/locked"], ["t1/shut", "t2/shut"]):
            yield [*flags, *pair], None
    for args in (["a", "nope"], ["nope", "a"], ["a"], [], ["a", "b", "same"], ["-U", "x", "a", "b"],
                 ["--bogus", "a", "b"], ["-N", "a", "nope"], ["-Nu", "nope", "a"], ["-N", "nope", "nada"],
                 ["-U"], ["--label"], ["--brief=1", "a", "b"], ["--label=1", "--label=2", "--label=3", "a", "b"],
                 ["--", "a", "b"], ["-u", "--", "a", "b"], ["d1", "nope"], ["--color=pink", "a", "b"]):
        yield args, None
    yield ["-u", "--label=in", "--label=a", "-", "a"], b"hi\nb\n"
    yield ["--label=a", "--label=in", "-u", "a", "-"], b"a\nb\n"
    yield ["-q", "a", "-"], b"zzz"
    yield ["-s", "-", "-"], b"zzz"
    yield ["-", "d1"], b"zzz"
    yield ["d1", "-"], b"zzz"


def first_difference(want, got):
    if want[0] != got[0]: return f"status {got[0]}, want {want[0]} {got[2][:150]}"
    for w, g in zip(want[1:], got[1:]):
        for x, y in zip(w.split(b"\n") + [b"<end>"], g.split(b"\n") + [b"<end>"]):
            if x != y: return f"\n  want {x[:150]}\n  got  {y[:150]}"


def check_fixed(job):
    bdiff, part, parts = job
    bad = total = 0
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for i, (args, stdin) in enumerate(fixed_cases(root, quotes_names_alike())):
            if i % parts != part: continue
            total += 1
            want = run(["diff", *args], root, stdin)
            got = run([bdiff, *args], root, stdin)
            if got != want:
                bad += 1
                if bad <= 2: print(f"DIFFERS: diff {args}: {first_difference(want, got)}")
    return total, bad


def random_text(r, lines, kinds):
    words = [b"", b"}", b"\treturn x;", b"end"] + [b"line %d" % i * r.randint(1, 3) for i in range(kinds)]
    text = b"".join(r.choice(words) + b"\n" for _ in range(lines))
    return text[:-1] if text and r.random() < 0.2 else text


def edit(r, text, every):
    lines, out, i = text.splitlines(keepends=True), [], 0
    while i < len(lines):
        k = r.randrange(every * 6)
        if k == 0: i += r.randint(1, 9)
        elif k == 1: out.append(b"new %d\n" % r.randrange(999))
        elif k == 2: out += lines[i:i + r.randint(1, 9)]
        elif k == 3: out.append(lines[i].replace(b"e", b"E")); i += 1
        elif k == 4 and len(lines) > 30: j = r.randrange(len(lines) - 20); out += lines[j:j + r.randint(5, 20)]
        else: out.append(lines[i]); i += 1
    return b"".join(out)


def count_changes(patch):
    return sum(1 for l in patch.split(b"\n")[2:] if l[:1] in (b"+", b"-"))


def check_random(job):
    bdiff, seed, rounds = job
    r = random.Random(seed)
    stats = {"runs": 0, "bad": 0, "same_text": 0, "ours": 0, "gnu": 0, "files": 0, "least": 0}
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for n in range(rounds):
            size = r.choice([3, 30, 300, 3000, 12000 if n % 9 == 0 else 100])
            a = random_text(r, r.randrange(size) + 1, r.choice([1, 8, 200, 100000]))
            b = edit(r, a, r.choice([2, 10, 60, 400])) if r.random() < 0.9 else random_text(r, r.randrange(size) + 1, 8)
            (root / "a").write_bytes(a); (root / "b").write_bytes(b)
            _, gnu, _ = run(["diff", "-au", "a", "b"], root)
            _, least, _ = run(["diff", "-aud", "a", "b"], root)
            for algorithm in ALGORITHMS:
                for style in (["-au"], ["-aU0"], ["-a"]):
                    code, patch, err = run([bdiff, *style, *algorithm, "a", "b"], root)
                    stats["runs"] += 1
                    ok = code == (a != b) and not err and bool(patch) == (a != b)
                    if ok and patch:
                        done = run(["patch", "-s", "-f", "-o", "out", "a"], root, patch)
                        ok = done[0] == 0 and (root / "out").read_bytes() == b
                    if not ok:
                        stats["bad"] += 1
                        keep = Path(tempfile.mkdtemp(prefix="bdiff-fail-"))
                        shutil.copy(root / "a", keep); shutil.copy(root / "b", keep)
                        print(f"FAILED: seed {seed} round {n} {style + algorithm}, inputs in {keep}: {code} {err[:200]}")
                    if style == ["-au"]:
                        if algorithm == ["--minimal"] and count_changes(patch) > count_changes(least):
                            stats["bad"] += 1
                            print(f"NOT MINIMAL: seed {seed} round {n}: {count_changes(patch)} > {count_changes(least)}")
                        if not algorithm:
                            stats["files"] += 1
                            stats["same_text"] += patch == gnu
                            stats["ours"] += count_changes(patch); stats["gnu"] += count_changes(gnu)
                            stats["least"] += count_changes(least)
    return stats


def main():
    p = argparse.ArgumentParser()
    p.add_argument("bdiff", nargs="?", default=str(Path(__file__).parent.parent / "build/bdiff"))
    p.add_argument("--rounds", type=int, default=240)
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--seed", type=int, default=1)
    o = p.parse_args()
    bdiff = os.path.abspath(o.bdiff)
    with ProcessPoolExecutor(o.jobs) as pool:
        parts = o.jobs * 4
        fixed = [pool.submit(check_fixed, (bdiff, i, parts)) for i in range(parts)]
        jobs = [(bdiff, o.seed * 1000 + i, max(1, o.rounds // parts)) for i in range(parts)]
        total = {}
        for s in pool.map(check_random, jobs):
            for k, v in s.items(): total[k] = total.get(k, 0) + v
        cases, wrong = (sum(n) for n in zip(*(f.result() for f in fixed)))
    if not quotes_names_alike(): print("left out names that this GNU diff quotes in its own way")
    print(f"fixed: {cases - wrong}/{cases} same bytes and status as GNU diff")
    print(f"random: {total['runs'] - total['bad']}/{total['runs']} patches rebuilt the new file")
    print(f"default algorithm: {total['same_text']}/{total['files']} patches identical to GNU's; "
          f"changed lines {total['ours']} (GNU {total['gnu']}, minimal {total['least']})")
    return 1 if wrong or total["bad"] else 0


if __name__ == "__main__":
    sys.exit(main())
