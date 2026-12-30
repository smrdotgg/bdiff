#!/usr/bin/env python3
"""Checks every option of GNU diff against bdiff, called as `diff`.

  tests/options.py [BDIFF] [--rounds N] [--jobs N] [--seed N] [--show N] [--no-fixed]

Both programs get the same random files and options, or one of the fixed command lines below, and must
write the same bytes to standard output and standard error and exit with the same status. The files
are made so that only one shortest list of changes exists, because GNU diff may pick another one of
several.
"""
import argparse, os, random, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

GNU = shutil.which("diff")
UTF8 = "C.UTF-8" if sys.platform == "linux" else "en_US.UTF-8"
ENV = {**os.environ, "LC_ALL": "C", "TZ": "America/New_York"}
LINES = ["%d: some words", "\tindented %d", "int f%d(void)", "a\tb\t%d", "x  y %d", "  sub s%d { ", "Mixed CASE %d", "tail %d  ",
         "caf\u00e9 %d \u3042\u3044", "bell\x07 %d", "over\rwritten %d\tx", "back\bspace %d\ty", "%d", "$var%d = 1;", "_x%d", ".%d",
         "long %d " + "abcdefgh " * 20, "\t\t%d\t\t|", "ends %d\r"]


def call(program, args, cwd, stdin=b"", env=ENV):
    """Runs a program under the name `diff`, as one that replaces it would be."""
    try:
        p = subprocess.run(["diff", *args], executable=program, cwd=cwd, input=stdin, capture_output=True, env=env, timeout=20)
    except subprocess.TimeoutExpired:
        return -1, b"", b"timed out"
    return p.returncode, p.stdout, p.stderr


# Options that ignore a difference, and what makes that difference in a line.
LOOSE = {"-w": lambda x: x.replace(b" ", b"").replace(b"\t", b""), "-b": lambda x: x.replace(b" ", b"    "), "-Z": lambda x: x + b" \t   ",
         "-E": lambda x: x.expandtabs(8), "-i": bytes.swapcase}


def make_files(r, loosen=lambda x: x):
    """Two files. In one of them `loosen` changes the lines that are equal otherwise."""
    n = r.choice([0, 1, 3, 8, 20, 60])
    loose_old = r.random() < 0.5
    serial = iter(range(10 ** 6))
    fresh = lambda: (r.choice(LINES) % next(serial)).encode()
    old, new = [], []
    every = r.choice([2, 5, 12])
    blank_ok = True  # blank lines stay apart, so that each has one partner
    for _ in range(n):
        kind = r.randrange(every * 3)
        line = fresh()
        if kind == 0: old.append(line)
        elif kind == 1: new.append(line)
        elif kind == 2: old.append(line); new.append(fresh())
        elif kind == 3: old.append(line); new.append(vary(r, line))
        elif kind == 4 and blank_ok:
            r.choice([old, new]).append(r.choice([b"", b"", b"  ", b"\t", b"\r"]))
            for _ in range(3): line = fresh(); old.append(line); new.append(line)
        elif kind == 5: old += [fresh() for _ in range(r.randint(1, 4))]; new += [fresh() for _ in range(r.randint(1, 4))]
        else: old.append(loosen(line) if loose_old else line); new.append(line if loose_old else loosen(line))
    ends = [b"" if r.random() < 0.15 else b"\n" for _ in range(2)]
    return tuple(b"\n".join(x) + end if x else b"" for x, end in zip((old, new), ends))


def vary(r, line):
    """The same line but for white space or case."""
    k = r.randrange(7)
    if k == 0: return line + r.choice([b" ", b"\t", b"\r", b" \t "])
    if k == 1: return line.replace(b" ", b"  ")
    if k == 2: return line.replace(b" ", b"")
    if k == 3: return line.swapcase()
    if k == 4: return line.expandtabs(8)
    if k == 5: return b" " + line
    return line.rstrip()


def random_options(r):
    o = []
    style = r.choice([[], ["-u"], ["-c"], ["-U%d" % r.randrange(6)], ["-C", str(r.randrange(6))], ["-e"], ["-f"], ["-n"], ["-y"], ["-y"],
                      ["-D", "NAME"], ["--normal"], ["-q"], ["-p"], ["-up"], ["-u", "-%d" % r.randrange(9)], ["-c", "-%d" % r.randrange(9)],
                      ["--unified=%d" % r.randrange(5)], random_formats(r)])
    o += style
    if "-y" in style:
        if r.random() < 0.8: o += ["-W", str(r.choice([1, 2, 5, 9, 10, 13, 20, 24, 33, 40, 41, 79, 80, 200]))]
        for x in ("--left-column", "--suppress-common-lines", "--sdiff-merge-assist"):
            if r.random() < 0.2: o.append(x)
    for x in ("-i", "-E", "-Z", "-b", "-w", "-B", "--strip-trailing-cr", "-a", "-d", "-s", "-t", "-T", "--suppress-blank-empty", "--color=always"):
        if r.random() < 0.12: o.append(x)
    if r.random() < 0.1: o.append("--tabsize=%d" % r.choice([1, 2, 3, 4, 7, 16]))
    if r.random() < 0.15: o += ["-I", r.choice(["^$", "some", "^\\t", "[0-9]$", "x\\|y", "^[[:space:]]*$", "\\w\\+ [[:digit:]]\\{1,2\\}\\b", "\\(.\\)\\1"])]
    if r.random() < 0.15: o += ["-F", r.choice(["^[a-z]", "sub", "f1", "^_"])]
    if r.random() < 0.05: o += ["--label", "one"]
    if r.random() < 0.05: o += ["--label", "two words"]
    if r.random() < 0.05: o.append("--palette=ad=1;32:de=1;31:ln=33:hd=4")
    r.shuffle(o) if not any(x in o for x in ("-W", "-I", "-F", "-C", "-D", "--label")) else None
    return o


def random_formats(r):
    pieces = ["%<", "%>", "%=", "%%", "text", "\n", "%df", "%5dl", "%-6dn|", "%03de", "%.3dm", "%xF", "%XL", "%oN", "%dE", "%dM", "%c'\\012'", "%c':'",
              "%(n=1?one:%dn)", "%(N=0?none:%(e=E?same:%dE))", "%(3=3?yes)", "%z", "%", "%5", "%c'", "%(n", "%'d", "(", ")", ":"]
    lines = ["%l", "%L", "%%", "[", "]\n", "%dn", "%4dn:", "%-4dn", "%.2dn", "%c'\\011'", "%xn", "%q", "%<", "%", "\n"]
    text = lambda source: "".join(r.choice(source) for _ in range(r.randint(0, 5)))
    o = ["--%s-group-format=%s" % (k, text(pieces)) for k in ("old", "new", "unchanged", "changed") if r.random() < 0.6]
    o += ["--%s-line-format=%s" % (k, text(lines)) for k in ("old", "new", "unchanged") if r.random() < 0.4]
    return o or ["--line-format=" + text(lines)]


def random_regex(r, depth=0):
    atoms = ["a", "b", "ab", ".", "1", "_", "\\w", "\\W", "\\s", "\\S", "[ab]", "[^a]", "[a-b1]", "[[:alpha:]]", "[^[:space:]]", "[]a]", "\u00e9", "[\u00e9a]", "\\.", "\\*"]
    spots = ["^", "$", "\\<", "\\>", "\\b", "\\B", "\\`", "\\'"]
    text = ""
    for _ in range(r.choice([1, 1, 2, 3, 4])):
        k = r.random()
        if k < 0.15: text += r.choice(spots); continue
        piece = "\\(" + random_regex(r, depth + 1) + "\\)" if k < 0.4 and depth < 3 else r.choice(atoms)
        text += piece
        repeats = ["*", "*", "\\?", "\\{0,1\\}", "\\{,1\\}", "**"]
        # The C library copies a group that has to match more than once, and then finds places in it that
        # are not there: `\(.\(a\)*\b.\?\)\{2,\}` matches `_--`, but the same written out does not.
        bare = piece
        for a in atoms:
            if a[0] == "[": bare = bare.replace(a, "")
        if not any(s in bare for s in spots): repeats += ["\\+", "\\{2\\}", "\\{1,2\\}", "\\{2,\\}"]
        if r.random() < 0.4: text += r.choice(repeats)
    if r.random() < 0.2: text += "\\|" + random_regex(r, depth + 1)
    return text


# How many of the random cases are about regular expressions alone.
REGEX_SHARE = 0.2


def random_case(r, root):
    if r.random() < REGEX_SHARE:
        (root / "a").write_text("".join(r.choice(["a", "b", "a", "b", "1", "_", " ", ".", "*", "\u00e9"]) for _ in range(r.randint(0, 7))) + "\n"); (root / "b").write_bytes(b"")
        return ["-I", random_regex(r), "a", "b"], b"", {**ENV, "LC_ALL": r.choice(["C", UTF8])}
    loose = r.choice(list(LOOSE)) if r.random() < 0.25 else None
    a, b = make_files(r, LOOSE[loose]) if loose else make_files(r)
    (root / "a").write_bytes(a); (root / "b").write_bytes(b)
    env = ENV if r.random() < 0.7 else {**ENV, "LC_ALL": UTF8}
    return ([loose] if loose else []) + random_options(r) + ["a", "b"], b"", env


def fixed_cases(root):
    def put(name, data):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data.encode() if isinstance(data, str) else data)
        os.utime(path, (86400 * 200, 86400 * 200))

    put("a", "a\nb\nc\nd\ne\nf\ng\nh\n"); put("b", "a\nX\nc\nd\n\nf\ng\nH\n"); put("c", "a\n"); put("star", "ab*\n"); put("none", "")
    put("noend1", "a\nb"); put("noend2", "a\nb\n"); put("noend3", "a\nc"); put("dots1", "xq\n"); put("dots2", ".\n.\nq\n.")
    put("code1", "int main(void) \n{\n1\n2\n3\n4\n5\n6\n7\n  sub foo bar baz quux 0123456789 0123456789 0123456789\n8\n9\nq\nw\nr\n")
    put("code2", "int main(void) \n{\n1\n2\n3\n4\n5\nX\n7\n  sub foo bar baz quux 0123456789 0123456789 0123456789\n8\n9\nq\nw\nR\n")
    put("wide1", "h\u00e9llo w\u00f6rld \u3042\u3044\u3046\ne\u0301 combining\tx\n"); put("wide2", "h\u00e9llo w\u00f6rld \u3042\ne\u0301 combined\tx\n"); put("raw", b"a\xff\xfeb\tc\n\xe3\x81\n")
    put("fold1", "\u00e9A\nSTRA\u00dfE\nq\n"); put("fold2", "\u00c9a\nstra\u00dfe\nq\n")
    moves = [pre + "%s" + end for pre in ("\b", "a\b", "ab\b\b\b", "a\r", "a\rbc", "a\t\b", "abc", "\u00e9") for end in ("x", "\bx", "\r\ty")]
    put("moves1", "".join(m % "\t" + "%d\n" % n for m in moves for n in range(1, 9))); put("moves2", "".join(m % (" " * n) + "%d\n" % n for m in moves for n in range(1, 9)))
    put("tight", "".join("x%dy\n" % n for n in range(40)) + "old\nend1\nend2\nend3\n"); put("loose", "".join("x   %d   y   \n" % n for n in range(40)) + "new\nend 1\nend 2\nend 3\n")
    for name in "old", "new": put("spike-" + name, name + "\n" + "x\n" * 64 + "y" * 1000 + "\nx\n" + name + "\nend\n")
    put("patterns", "*.o  \n\n  only\nA\n")
    for name, text in {"x/A": "1", "y/a": "2", "x/b": "1", "y/b": "2", "x/c.o": "q", "x/s/b.o": "1", "y/s/b.o": "2", "x/s/Z": "3", "x/only": "k", "y/yonly": "k",
                       "x/same": "s", "y/same": "s", "y/n": "t", "x/.hid": "1", "y/.hid": "2", "x/kind/f": "1", "y/kind": "f",
                       "u/A": "1", "u/a": "2", "u/B": "3", "v/a": "4", "v/b": "5", "v/B": "6", "u/c": "7", "v/C": "8", "v/c": "9", "u/D": "1", "u/dD": "2", "v/d": "3", "v/Dd": "4",
                       "g/q": "a", "h/q": "b", "k1/d/f": "1", "k2/d/f": "2", "k3/d/f": "1"}.items(): put(name, text + "\n")
    put("g/bin", b"\0x"); put("h/bin", b"\0y"); put("g/open", "a"); put("h/open", "a")
    for name, to in {"x/l": "b", "y/l": "c", "x/m": "b", "y/m": "b", "x/n": "b", "x/xlink": "b", "dang": "nowhere", "dang2": "nowhere", "dang3": "elsewhere", "l1": "a", "l2": "b"}.items():
        os.symlink(to, root / name)
    # The same device or pipe in both directories, and another one.
    (root / "m").mkdir(); (root / "n").mkdir(); os.mkfifo(root / "fifo")
    for d in "m", "n":
        for name, to in {"null": "/dev/null", "pipe": "../fifo", "other.o": "/dev/null" if d == "m" else "/dev/zero"}.items(): os.symlink(to, root / d / name)
    put("i/plain", "1\n"); (root / "j").mkdir(); os.symlink("plain", root / "i/link")

    pair = ["a", "b"]
    for text in """-W 10 -W 20 -y|-y -W 20 -W 20|-U1 -C2|-u -U1|-U 5 -U 1|-U1 -U5|-U|-W x|-W|-C -1|-U 0x1|-U +1|-U 1k|--context=2 -u|-C1 -c|-c -5|-c5|-1|-3 -4 -u|-1 -u -2|--unified -1|--unified=1 -u|-U1 -u -0|-01u|-u -0 -0|-c1|-1 -c|-12 -u|-u1|-1u2|-U1 -5
        -U9 -5|-p1|-p -1 -u|-u -|--tabsize=3 --tabsize=4 -t|--tabsize=0|--tabsize=x|-W 0 -y|--horizon-lines=x|--horizon-lines=2|-D A -D B|-D A --ifdef=A|-D A -u|--line-format=%l --line-format=%L|--line-format=%q
        --old-group-format=%z|--unchanged-group-format= --old-group-format=[%<] --changed-group-format=(%<|--line-format= -y|--from-file=a --to-file=b|--from-file=a|--from-file|-F x -F [|--sdiff-merge-assist
        --inhibit-hunk-merge|--binary|--show|--ignore|--ignore-f|--no|--s|--un|--un=3|--left|--new|--old|--ex|--pa|--re|--rec|-y --left-column --suppress-common-lines|--left-column --suppress-common-lines|-j|--color=no
        --color=yes|--color=none|--color=tty|--color=alw|--color=|-3|-e -e|-y -y|-f -e|-S a|-S a -S b|-l -q|--GTYPE-group-format=x|-D|-H|-Hu0|-T5|-u5 -c|--ed --normal|--strip|--palette|--help=1|-I|-x|-h|-P|-y -q
        -u -c|-n -e|-y --normal|---no-directory|---no-dir|---x|---presume-output-tty -u --color=auto|---presume-output-tty -u --color|--presume-output-tty|--color=always --palette=rs|--color=always --palette=xx=1|--color=always --palette=ad:de=3
        --color=always --palette=ad=x|--color=always --palette=ad=1:::de=\\e\\061\\x41\\q^[^?=\u00e9|--color=always --palette=ad=1\\|--color=always --palette=adx=1|--color=always --palette=a|--color=always --palette=rs=:hd=:|--color=always --palette=:|--color=always --palette=ad=1:|--color=never --palette=xx=1|-l|-l -u|--color=always -l|-l -y|-ly -W20|-lD X|-X nope|-X patterns|-p -y|-p -e|-p --normal|-p -q|-F X -u|-- -u|-u --|-uq|-us|-qs|-L 1 -L 2 -L 3
        --width=20 -y|-W 99999999999999999999|-U 99999999999999999999|--from-file=a --from-file=b|--recursive --rec""".replace("\n", "|").split("|"):
        yield text.split() + pair, b"", ENV
    for args in (["--from-file=a", "b", "x", "a"], ["--to-file=a", "b", "nope", "c"], ["--from-file=x", "a", "b"], ["--from-file=x", "y"], ["--from-file=nope", *pair], ["--to-file=a"], ["--from-file=a"],
                 ["--from-file=a", "-q", "b", "b"], ["--from-file=x", "-q", "y", "y"], ["--from-file=a", "-u", "b", "c"], ["--to-file=x", "-s", "y", "b"], ["-v", *pair, "z"][1:], [], ["a"], ["a", "b", "c", "d"], ["-u", "a"],
                 ["--line-format=%c'\\012'%3dn %%", *pair], ["-D", "", *pair], ["-D", "A B", *pair], ["--changed-group-format=%c'ab'", *pair], ["--changed-group-format=%c'\\'", *pair], ["--changed-group-format=%c'\\0'", *pair]):
        yield args, b"", ENV
    for r in ("\\)", "[[:foo:]]", "[b-a]", "a\\{2", "a\\{2,1\\}", "\\{1\\}", "*", "\\1", "\\(a\\)\\2", "[[:alpha:", "a\\{x\\}", "a\\{,2\\}b", "a\\{99999\\}", "\\(", "\\(\\)", "a**", "^*ab", "x\\|*", "\\+", "b\\?\\*", "[]a]b",
              "[^]a]", "a\\|", "\\(^a\\)", "a^b", "ab$x", "\\(ab*\\)$", "[\\n]", "\\wb", "a\\b", "\\<ab\\>", "\\`ab", "ab\\*\\'", "[a", "[.", "[[.a.]]b", "[[=a=]]b", "[[.space.]]", "ab\\*\\n", "\\.", "a\\Bb", "[a-]b", "", "[", "a\\", "x\nab",
              "\\(a\\)\\(b\\).", "\\(a*\\)*b", "\\(a\\|b\\)\\{2\\}\\*", "\\W", "\\S\\{3\\}$", "[^a-z]$", "a.\\*", "^.\\{3\\}$", "^.\\{4\\}$", "\\(x\\)*ab", "[a", "A", "[[:upper:]]", "[^[:upper:][:digit:]]\\+\\*", "^^", "^^*ab", "\\(^^*a\\)", "x\\|^^*a", "^**a"):
        yield ["-I", r, "star", "none"], b"", ENV
        yield ["-u", "-F", r, "star", "c"], b"", ENV
    for r in ("^.\\{8\\}w", "\u00e9", "[[:alpha:]]\\{5\\} w", "^h\\w", "\u3042.", "\u3042$", "[^\u3042]$", "\\bw"):
        for env in (ENV, {**ENV, "LC_ALL": UTF8}): yield ["-I", r, "wide1", "none"], b"", env
    for o in ("-u", "-U0", "-U1", "-U2", "-U9", "-c", "-C2", "-y", "", "-e", "-n", "-D X"):
        for names in (["tight", "loose"], ["loose", "tight"]): yield ["-w", *o.split(), *names], b"", ENV
    for o in ("-E", "-E --tabsize=1", "-E --tabsize=2", "-E --tabsize=3 -Z", "-E --tabsize=4 -i", "-Eb"): yield o.split() + ["moves1", "moves2"], b"", ENV
    for pairs in (("noend1", "noend2"), ("noend2", "noend1"), ("noend1", "noend3"), ("noend1", "noend1"), ("noend3", "none"), ("none", "noend1"), ("dots1", "dots2"), ("code1", "code2"), ("a", "b"), ("a", "a"), ("c", "none"),
                  ("none", "none"), ("wide1", "wide2"), ("raw", "wide1"), ("none", "nope"), ("l1", "l2"), ("dang", "a"), ("dang", "dang2"), ("fold1", "fold2"), ("spike-old", "spike-new")):
        for o in ("", "-u", "-c", "-e", "-f", "-n", "-y -W20", "-y -W37", "-yt -W30", "-y --left-column", "-y --suppress-common-lines -W20", "-D X", "-b", "-Z -y -W20", "-E", "-B", "-i", "--strip-trailing-cr", "-q", "-qs", "-s", "-ys -W20",
                  "-Ds X", "-p", "-pU1", "-F sub -U1", "-F sub -F main -c1", "-F X -U0", "-t", "-T", "-N", "-P", "--no-dereference", "--no-dereference -s", "--no-dereference -N", "--line-format=%L", "--unchanged-line-format=", "-be", "-bn", "-w", "-ew", "-l"):
            for env in ((ENV, {**ENV, "LC_ALL": UTF8}) if pairs[0] in ("wide1", "raw", "a", "fold1") else (ENV,)): yield o.split() + list(pairs), b"", env
    for o in ("-r", "-rq", "-rs", "-rN", "-rP", "-P", "-N", "-ru", "-rc", "-ry -W20", "-ry", "-re", "-rn", "-rD X", "-D X", "-r --line-format=x", "-rl", "-r -x *.o", "-r -x *.o -x only", "-r -X patterns", "-r -X patterns -x b", "-rq -X -", "-r -S m",
              "-r -S c", "-S m", "-r --no-dereference", "-rN --no-dereference", "-rs --no-dereference", "--no-dereference", "--ignore-file-name-case -r", "-r -x S --ignore-file-name-case", "-r --ignore-file-name-case -x S",
              "-r --ignore-file-name-case --no-ignore-file-name-case", "-rq -x [!b]", "-rq -x [^b]", "-rq -x s/b.o", "-rq -x \\b", "-rq -x s/", "-rq -x ?", "-rq -x [a-m]*", "-rq -x [", "-rq -x [[:lower:]]", "-rq -x *n*", "-rq -x .*", "-rq -x b\\",
              "---no-directory", "-r --ignore-file-name-case -S M", "-rb", "-rqb", "-r --label Q", "-rs -x *", "-ri", "-rB", "-rp", "-ry --suppress-common-lines", "-rys", "-ry --sdiff-merge-assist", "-rqs --sdiff-merge-assist", "-rN --no-dereference --sdiff-merge-assist", "-y", "-l", "---no-directory -r"):
        for dirs in (("x", "y"), ("y", "x"), ("u", "v"), ("v", "u"), ("g", "h"), ("x", "x"), ("i", "j"), ("j", "i"), ("m", "n"), ("x", "nope"), ("nope", "x"), ("a", "x"), ("x", "a"), ("x/b", "y"), ("u/A", "v"), ("v", "u/A"), ("k1", "k2"), ("k1", "k1"), ("k1", "k3"), ("nope", "k1")):
            yield o.split() + list(dirs), b"b\n", ENV
    for args, text in ((["-u", "-", "a"], b"a\n"), (["-y", "a", "-"], b"a\nq\n"), (["-c", "--label=in", "-", "a"], b"a\n"), (["-e", "-", "a"], b"a"), (["-b", "-", "noend2"], b"a \nb"), (["-", "x"], b"")): yield args, text, ENV
    for args in (["--from-file=-", "a", "c"], ["--from-file=-", "nope", "c", "a"], ["--from-file=-", "nope", "c", "-", "c"], ["--to-file=-", "a", "-", "c", "c"], ["--from-file=-", "x", "c"], ["-", "-"], ["-s", "-", "-"], ["-q", "-", "a"],
                 ["-", "g/bin"], ["-a", "g/bin", "-"], ["-q", "g/bin", "-"], ["-b", "-q", "a", "-"], ["-y", "-", "-"], ["-N", "-", "nope"], ["-N", "nope", "-"], ["/dev/null", "g/bin"], ["/dev/null", "a"], ["-u", "a", "/dev/null"],
                 ["-qs", "/dev/null", "none"], ["-", "nope"], ["x//", "y"], ["-r", "x/.", "y///"], ["-rN", "x//s", "y/s/"], ["", "a"], ["a", ""], ["a", "b/"], ["/dev/stdin", "a"], ["x", "/dev/null"]):
        for text in (b"a\n", b"\0x", b"", b"\0" * 9000): yield args, text, ENV
    for env in ({"LC_ALL": UTF8}, {"LC_ALL": "", "LC_TIME": UTF8, "LANG": "C"}, {"LC_ALL": "", "LANG": ""}, {"LC_ALL": "", "LANG": UTF8}, {"LC_ALL": "", "LC_TIME": "POSIX", "LANG": UTF8}, {"POSIXLY_CORRECT": "1"}):
        for args in (["-c", *pair], ["-u", *pair], ["a", "-u", "b"], ["a", "b", "-u"]): yield args, b"", {**ENV, **env}


def without_now(result):
    """The time of standard input, and on macOS that of /dev/null, is the current one, so only its form can be compared."""
    code, out, err = result
    return code, re.sub(rb"(?m)^((?:---|\+\+\+|\*\*\*) (?:-|/dev/\w+)\t).*?( [-+]\d{4})?$", rb"\1NOW\2", out), err


def comparable(args, env):
    """On macOS, C's isprint counts single bytes of a UTF-8 character as printable, so GNU diff puts tabs
    after them elsewhere there."""
    return sys.platform == "linux" or env["LC_ALL"] == "C" or not {"-t", "-yt"} & set(args)


def compare(bdiff, args, cwd, stdin, env):
    want = call(GNU, args, cwd, stdin, env)
    got = call(bdiff, args, cwd, stdin, env)
    if any(a in ("-", "/dev/stdin", "/dev/null") or a.endswith("-file=-") for a in args): want, got = without_now(want), without_now(got)
    if got[0] == -1: return "timed out"
    if want[0] == -1: return None  # GNU diff takes for ever with some regular expressions
    if want == got: return None
    if any(a.startswith("-") and "l" in a for a in args):  # the date at the top of a page
        now = rb"(?m)^(\d{4}-\d\d-\d\d \d\d:\d\d|[A-Z][a-z]{2} [ \d]\d \d\d:\d\d \d{4}) "  # GNU's pr and that of macOS
        want, got = (tuple(re.sub(now, b"", x) if isinstance(x, bytes) else x for x in r) for r in (want, got))
        if want == got: return None
    for name, w, g in (("status", want[0], got[0]), ("output", want[1], got[1]), ("errors", want[2], got[2])):
        if w == g: continue
        if name == "status": return f"status {g}, want {w}; errors {got[2][:120]} want {want[2][:120]}"
        for x, y in zip(w.split(b"\n") + [b"<end>"], g.split(b"\n") + [b"<end>"]):
            if x != y: return f"{name}\n    want {x[:170]}\n    got  {y[:170]}"


def job(work):
    bdiff, part, parts, seed, rounds, fixed_too = work
    total, wrong = 0, []
    r = random.Random(seed * 1000 + part)
    with tempfile.TemporaryDirectory(dir="/dev/shm" if os.path.isdir("/dev/shm") else None) as tmp:
        fixed, rand = Path(tmp, "fixed"), Path(tmp, "random")
        fixed.mkdir(); rand.mkdir()
        for i, (args, stdin, env) in enumerate(fixed_cases(fixed) if fixed_too else ()):
            if i % parts != part or not comparable(args, env): continue
            total += 1
            found = compare(bdiff, args, fixed, stdin, env)
            if found: wrong.append(("fixed", args, env["LC_ALL"], found))
        for i in range(rounds):
            args, stdin, env = random_case(r, rand)
            if not comparable(args, env): continue
            total += 1
            found = compare(bdiff, args, rand, stdin, env)
            if found: wrong.append((f"seed {seed} part {part} round {i}", args, env["LC_ALL"], found))
    return total, wrong


def main():
    p = argparse.ArgumentParser()
    p.add_argument("bdiff", nargs="?", default=str(Path(__file__).parent.parent / "build/bdiff"))
    p.add_argument("--rounds", type=int, default=3000)
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--show", type=int, default=12)
    p.add_argument("--no-fixed", action="store_true", help="only random options")
    o = p.parse_args()
    parts = o.jobs * 4
    with ProcessPoolExecutor(o.jobs) as pool:
        results = list(pool.map(job, [(os.path.abspath(o.bdiff), i, parts, o.seed, o.rounds // parts, not o.no_fixed) for i in range(parts)]))
    total, wrong = sum(t for t, _ in results), [w for _, ws in results for w in ws]
    for where, args, locale, found in wrong[:o.show]: print(f"DIFFERS ({where}, {locale}): diff {args}\n  {found}")
    print(f"options: {total - len(wrong)}/{total} same bytes and status as GNU diff")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
