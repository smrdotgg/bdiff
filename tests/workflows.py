#!/usr/bin/env python3
"""Checks that programs which call `diff` do the same when `diff` is bdiff.

  tests/workflows.py [BDIFF] [--need NAME,NAME...]

Each workflow runs twice in fresh copies of the same files: with GNU diff, and with a folder in front of
PATH where `diff` is bdiff, and must call it as often. Everything written to standard output, standard error and the files must be
the same. A workflow whose programs are not installed is skipped, unless --need names it.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PLAIN = {k: v for k, v in os.environ.items() if not k.startswith(("LC_", "LANG", "GIT_"))}
ENV = {**PLAIN, "LC_ALL": "C.UTF-8", "TZ": "UTC", "TERM": "xterm", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null",
       "GIT_AUTHOR_NAME": "A", "GIT_AUTHOR_EMAIL": "a@example.com", "GIT_COMMITTER_NAME": "A", "GIT_COMMITTER_EMAIL": "a@example.com",
       "GIT_AUTHOR_DATE": "2026-01-02T03:04:05Z", "GIT_COMMITTER_DATE": "2026-01-02T03:04:05Z", "DEBEMAIL": "a@example.com", "DEBFULLNAME": "A"}

# name: (programs it needs, shell script). `mine`, `old`, `yours`, `d1` and `d2` are there; $DIFF is the full path.
WORKFLOWS = {
    "patch": ("patch", """
        for style in -u -c -e -n '' -U0 -U1 -C5 -up; do
          [ "$style" = -n ] && continue
          diff $style old mine > "p$style"; echo "status $?"; cp old new; patch new < "p$style"; cmp new mine; patch -R new < "p$style"; cmp new old
        done
        diff -ruN d1 d2 > tree.patch; cp -r d1 out; (cd out && patch -p1) < tree.patch; diff -r out d2; echo "status $?" """),
    "ed": ("ed", "(diff -e old mine; echo w) > script; cp old new; ed -s new < script; cmp new mine"),
    "sdiff": ("sdiff", """
        sdiff old mine; sdiff -s -w 60 old mine; sdiff -l old mine; sdiff -iEbWB old mine; sdiff -t --tabsize=4 d1/a d2/a; sdiff -I '^#' old mine; sdiff d1 mine
        for keys in 'l\\nr\\nl\\nr\\nl\\nr\\nl\\nr\\n' 's\\nr\\nv\\nr\\nl\\nl\\nl\\nl\\nl\\n' 'q\\n' 'eb\\nel\\ner\\ned\\nr\\nr\\nr\\nr\\n'; do
          printf "$keys" | EDITOR=true sdiff -o merged -w 80 old mine; echo "status $?"; cat merged
        done; sdiff --diff-program="$DIFF" old mine"""),
    "diff3": ("diff3", """
        diff3 mine old yours; diff3 -m mine old yours; echo "status $?"; for o in -e -E -x -X -3 -A -i -ei; do diff3 $o mine old yours; echo "status $?"; done
        diff3 -m -L A -L B -L C mine old yours; diff3 -T mine old yours; diff3 --strip-trailing-cr mine old yours; diff3 --diff-program="$DIFF" -m mine old yours; cat old | diff3 -m mine - yours; diff3 mine d1 yours; diff3 mine nope yours; diff3 d1/bin mine old"""),
    "git": ("git", """
        git init -q -b main .; git add old; cp old f; git add f; git commit -qm one; cp mine f
        git difftool --no-prompt --extcmd="diff -u -L a -L b" -- f; git difftool -y -x 'diff --color=always -L a -L b -c' -- f
        git config diff.tool plain; git config difftool.plain.cmd 'diff "$LOCAL" "$REMOTE"'; git difftool -y -- f
        GIT_EXTERNAL_DIFF='sh -c '\\''diff -u -L "a/$0" -L "b/$0" "$1" "$4"; true'\\''' git diff
        git commit -qam two; git checkout -q -b side HEAD~; cp yours f; git commit -qam three; git merge -q main; git diff | sed 1,2d | cksum
        git config merge.tool three; git config mergetool.three.cmd 'diff3 -m "$LOCAL" "$BASE" "$REMOTE" | sed "s/_[0-9]\\{3,\\}//" > "$MERGED"'; git config mergetool.three.trustExitCode true
        yes | git mergetool >/dev/null 2>&1; sed 's/f_LOCAL.*/L/;s/f_BASE.*/B/;s/f_REMOTE.*/R/;s/_[0-9][0-9]*//g' f
        diff <(git show main:f) <(git show side:f); diff -u --label main --label side <(git show main:f) <(git show side:f)"""),
    "shell": ("bash", """
        diff <(sort old) <(sort mine); cat old | diff - mine; diff - mine < old; diff -q old mine >/dev/null || echo differ; diff -s old old; diff -u old mine | head -3
        diff -y --suppress-common-lines old mine | wc -l; diff --unchanged-line-format= --old-line-format= --new-line-format='%L' old mine; diff --old-line-format='%L' --unchanged-line-format= --new-line-format= old mine
        diff --changed-group-format='%<' --unchanged-group-format='' old mine; diff -D NEW old mine > merged; echo "status $?"; diff -rq d1 d2; diff -r d1 d2 | grep '^Only in' | sed 's/: /\\//'; diff -x '*.o' -r d1 d2
        diff -N old nope | wc -l; diff old nope; echo "status $?"; diff --version | head -n 1 | grep -o '[0-9.]*$'; diff --version | grep -Eo '[0-9]+\\.[0-9.]+' | head -n 1; diff --help | grep -c -- --unified; diff --version >/dev/null && echo has version; [ -z "$(diff old old)" ] && echo empty; diff -bBw old mine | wc -l
        diff -u old mine | grep -c '^[-+][^-+]'; ls d1 | diff - <(ls d2); find d1 -type f -exec sh -c 'diff -u "$1" "d2/${1#d1/}"' _ {} \\; ; cd d1 && for f in *; do diff -q "$f" ../d2; done"""),
    "autoconf": ("sh", """
        # What configure scripts and test suites ask of diff.
        if diff -u /dev/null /dev/null >/dev/null 2>&1; then echo 'has -u'; fi; if diff -U1 old old >/dev/null; then echo 'has -U'; fi
        diff /dev/null old | wc -l; diff -u /dev/null old | sed 2,3d; diff -u old /dev/null | tail -2; diff --strip-trailing-cr crlf old && echo same; diff -c /dev/null old | wc -l; diff -Naur d1 d2 | grep -av '^[-+][-+]' """),
    "vim": ("vim", """
        for o in internal,filler filler filler,icase filler,iwhite filler,iwhiteall filler,iblank,context:2; do
          vim -u NONE -N -i NONE -es -c "set diffopt=$(echo $o | sed s/internal,//)" -c 'e old' -c 'diffthis' -c 'vsp mine' -c 'diffthis' -c 'redir >> hl' \\
            -c 'for l in range(1, line("$")) | echo l diff_hlID(l, 1) diff_filler(l) | endfor' -c 'redir END' -c 'qa!' </dev/null
        done; cat hl
        vim -u NONE -N -i NONE -es -c 'set diffopt=filler' -c 'e old' -c 'diffthis' -c 'vsp mine' -c 'diffthis' -c '%diffput' -c 'windo w! >> both' -c 'qa!' </dev/null; cat both"""),
    "dpkg-source": ("dpkg-source dpkg-buildpackage", """
        mkdir -p pkg-1.0/debian/source && cd pkg-1.0; cp ../old main.c; mkdir sub; cp ../d1/a sub/a
        (cd .. && tar czf pkg_1.0.orig.tar.gz --mtime=@0 --owner=0 --group=0 --exclude=debian pkg-1.0)
        echo '3.0 (quilt)' > debian/source/format; printf 'pkg (1.0-1) unstable; urgency=low\\n\\n  * One.\\n\\n -- A <a@example.com>  Fri, 02 Jan 2026 03:04:05 +0000\\n' > debian/changelog
        printf 'Source: pkg\\nMaintainer: A <a@example.com>\\nStandards-Version: 4.6.0\\n\\nPackage: pkg\\nArchitecture: all\\nDescription: x\\n y\\n' > debian/control; printf '%%:\\n\\ttrue\\n' > debian/rules
        cp ../mine main.c; printf 'new\\nfile' > sub/new; rm sub/a; cp ../d2/a sub/b
        EDITOR=true dpkg-source --commit . change </dev/null 2>&1 | grep -v 'patch-header\\|/tmp'; sed '/^---$/,$!d;s/^\\(---\\|+++\\) \\(.*\\)\\t.*/\\1 \\2/' debian/patches/change
        cd ..; dpkg-source -b pkg-1.0 2>&1 | grep -v tmp; mkdir un; dpkg-source --no-check -x pkg_1.0-1.dsc un/x >/dev/null 2>&1; cat un/x/main.c un/x/sub/*
        sed -i 's/3.0 (quilt)/1.0/' pkg-1.0/debian/source/format; rm -rf pkg-1.0/debian/patches pkg-1.0/.pc; dpkg-source -b pkg-1.0 2>&1 | grep -v tmp; zcat pkg_1.0-1.diff.gz | sed 's/^\\(---\\|+++\\) \\(.*\\)\\t.*/\\1 \\2/' """),
    "quilt": ("quilt", """
        export QUILT_PATCHES=patches; cp old f; quilt new one.patch; quilt add f; cp mine f; quilt refresh; quilt diff; cat patches/one.patch; quilt new two.patch; quilt edit f </dev/null >/dev/null 2>&1; echo more >> f; quilt add g; echo g > g
        quilt refresh -p ab --no-timestamps; cat patches/two.patch; quilt diff -P one.patch; quilt diff -c 2 --combine one.patch; quilt diff --color=always | cat -v; quilt pop -a; cmp f old; quilt push -a; quilt files; cat f; quilt refresh -U 1; quilt diff -z"""),
    "colordiff": ("colordiff", "for o in -u -c '' -y -r; do colordiff --color=yes $o old mine | cat -v; done; colordiff -ru d1 d2 | cat -v"),
    "rcs": ("ci co rcsdiff rcsmerge", """
        cp old f; ci -q -t-text -m1 -d'2026-01-02 03:04:05' -l f; cp mine f; rcsdiff -u f; rcsdiff -c -q f | tail -n +3; rcsdiff -q -y f; ci -q -m2 -d'2026-01-03 03:04:05' -l f; sed 's/;.*author.*/;/' f,v
        co -q -p1.1 f | cmp - old; co -q -p1.2 f | cmp - mine; cp yours f; rcsmerge -q -r1.1 -r1.2 -p f; rcs -q -o1.2 f; cat f,v | tail -5"""),
    "diffstat": ("diffstat", "diff -ruN d1 d2 | diffstat; diff -c old mine | diffstat -p0; diff old mine | diffstat"),
    "emacs": ("emacs", """
        emacs -Q --batch --eval '(progn (require (quote diff)) (setq diff-command "diff") (with-current-buffer (diff-no-select "old" "mine" "-u" t) (princ (replace-regexp-in-string "\\\\(finished\\\\|Diff\\\\).*" "\\\\1" (buffer-string)))))' 2>/dev/null
        emacs -Q --batch --eval '(progn (require (quote ediff)) (setq ediff-diff-program "diff" ediff-diff3-program "diff3") (find-file "old") (find-file "mine") (with-temp-buffer (ediff-exec-process ediff-diff-program (current-buffer) t "" (expand-file-name "old") (expand-file-name "mine")) (princ (buffer-string))))' 2>/dev/null"""),
    "wdiff": ("wdiff", "wdiff old mine; wdiff -s -3 old mine"),
    "interdiff": ("interdiff", "diff -u old mine > a.patch; diff -u old yours > b.patch; interdiff a.patch b.patch | grep -v '^[-+][-+]'; combinediff a.patch /dev/null | grep -v '^[-+][-+]'; diff -u0 old mine | filterdiff | grep -v '^[-+][-+]'"),
}


def files(root):
    def put(name, data):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data.encode() if isinstance(data, str) else data)
    old = ["/* start */", "#include <a.h>", "", "int main(void)", "{", "\tint x = 1;", "\tint y = 2;", "", "\tprintf(\"caf\u00e9 %d\\n\", x);", "\tif (x)", "\t\ty++;", "", "\treturn y;", "}", "", "static void end(void)", "{", "\tx();", "\ty();", "\tz();", "}"]
    mine = old[:]; mine[5] = "\tint x = 10;"; mine[8:8] = ["\tcall(x);", "\t.", "."]; mine[-2:-2] = [""]; mine[3] = "int  main(VOID)"; mine[-1] = "} "
    yours = old[:]; yours[5] = "\tint x = 11;"; del yours[10]; yours.append("/* end */"); yours[1] = "#include <b.h>"
    for name, lines in ("old", old), ("mine", mine), ("yours", yours): put(name, "\n".join(lines) + "\n")
    put("crlf", "\r\n".join(old) + "\r\n")
    put("d1/a", "one\n\ttwo\nthree\n"); put("d2/a", "one\n\t2\nthree\nfour\n"); put("d1/same", "s\n"); put("d2/same", "s\n"); put("d1/gone", "g\n"); put("d2/new", "n\nm\n"); put("d1/s/x", "1\n"); put("d2/s/x", "2\n")
    put("d1/o.o", "1\n"); put("d2/o.o", "2\n"); put("d2/empty", ""); put("d1/tail", "x\ny"); put("d2/tail", "x\ny\n"); put("d1/bin", b"\0\1")
    for path in root.rglob("*"): os.utime(path, (1767323045, 1767323045))


def run(script, program):
    """Everything the script leaves behind."""
    with tempfile.TemporaryDirectory(prefix="workflow-") as tmp:
        tools, work, home = Path(tmp, "bin"), Path(tmp, "work"), Path(tmp, "home")
        for d in (tools, work, home): d.mkdir()
        calls = Path(tmp, "calls")
        calls.write_bytes(b"")
        (tools / "diff").write_text(f'#!/bin/bash\necho >> {calls}\nexec -a diff {program} "$@"\n')
        (tools / "diff").chmod(0o755)
        files(work)
        env = {**ENV, "PATH": f"{tools}:{ENV['PATH']}", "HOME": str(home), "DIFF": str(tools / "diff"), "TMPDIR": str(home)}
        try:
            p = subprocess.run(["bash", "-c", script], cwd=work, env=env, stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
            code, out, err = p.returncode, p.stdout, p.stderr
        except subprocess.TimeoutExpired as e: code, out, err = "timed out", e.stdout or b"", e.stderr or b""
        def clean(text):
            text = text.replace(tmp.encode(), b"TMP")
            text = re.sub(rb"/dev/fd/\d+", b"/dev/fd/N", text)
            text = re.sub(rb"\d{4}-\d\d-\d\d[ T]\d\d:\d\d:\d\d(\.\d+)?( [-+]\d{4})?", b"DATE", text)
            text = re.sub(rb"(f_(?:LOCAL|BASE|REMOTE|BACKUP))_\d+", rb"\1", text)
            return re.sub(rb"(f_[A-Z]+|merge|git-blob-|/)[._]?[A-Za-z0-9]{6}(?=[/_ \n])", rb"\1XXXXXX", text)
        left = {}
        for path in sorted(work.rglob("*")):
            name = str(path.relative_to(work))
            if path.is_file() and not path.is_symlink() and "/.git/" not in f"/{name}" and not name.endswith((".gz", ".xz", ".dsc", ".swp")): left[name] = clean(path.read_bytes())
        return {"calls": len(calls.read_bytes()), "status": code, "output": clean(out), "errors": clean(err), "files": left}


def first_difference(want, got):
    for key in ("output", "errors", "status", "files", "calls"):
        if want[key] == got[key]: continue
        if key in ("status", "calls"): return f"{key} {got[key]}, want {want[key]}"
        if key == "files":
            for name in sorted(set(want[key]) | set(got[key])):
                w, g = want[key].get(name), got[key].get(name)
                if w != g: return f"file {name}: " + ("only in one" if w is None or g is None else line_difference(w, g))
        return f"{key}: " + line_difference(want[key], got[key])


def line_difference(w, g):
    for x, y in zip(w.split(b"\n") + [b"<end>"], g.split(b"\n") + [b"<end>"]):
        if x != y: return f"\n    want {x[:200]}\n    got  {y[:200]}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("bdiff", nargs="?", default=str(Path(__file__).parent.parent / "build/bdiff"))
    p.add_argument("--need", default="", help="workflows that must not be skipped, separated by commas")
    o = p.parse_args()
    gnu, bdiff = shutil.which("diff"), os.path.abspath(o.bdiff)
    need = set(filter(None, o.need.split(",")))
    ready = [n for n, (programs, _) in WORKFLOWS.items() if all(map(shutil.which, programs.split()))]
    failed = bool(need - set(ready))
    for name in need - set(ready): print(f"{name}: not installed")
    with ThreadPoolExecutor(3) as pool:
        for name, (want, got) in zip(ready, pool.map(lambda n: (run(WORKFLOWS[n][1], gnu), run(WORKFLOWS[n][1], bdiff)), ready)):
            wrong = first_difference(want, got) or (not got["calls"] and "`diff` was never called")
            failed |= bool(wrong)
            print(f"{name}: " + (f"DIFFERS, {wrong}" if wrong else f"same ({got['calls']} calls of diff, {len(want['output'])} bytes of output, {len(want['files'])} files)"))
    skipped = [n for n in WORKFLOWS if n not in ready and n not in need]
    if skipped: print("skipped, not installed: " + ", ".join(skipped))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
