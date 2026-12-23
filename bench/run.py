#!/usr/bin/env python3
"""Times bdiff against other diff programs on bench/corpus.

  bench/run.py [CASE | generated | real]... [--runs N] [--tool NAME=PATH]... [--algorithms] [--report DIR]

The programs take turns, each with a few runs in a row, because the processor needs one or two to wake
up after a pause or a program that uses one core. Each row shows the fastest run. The number of changed lines
shows whether a program is fast only because its diff is longer. "Memory" is what the program
allocates; the peak also counts pages of the input files that it maps, which the system can drop.
All programs start outside a repository, because git does more work in one.
"""
import argparse, json, os, platform, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
C = ROOT / "corpus"
SQLITE = "sqlite/sqlite-amalgamation-{}/sqlite3.c"
CASES = {
    "same": ("few.old", "same.new", "90 MB, equal"),
    "few": ("few.old", "few.new", "90 MB, 10 lines changed"),
    "spread": ("spread.old", "spread.new", "90 MB, 1% of lines changed"),
    "dense": ("dense.old", "dense.new", "12 MB, every other line changed"),
    "unrelated": ("unrelated.old", "unrelated.new", "18 MB, nothing in common"),
    "moved": ("moved.old", "moved.new", "12 MB, blocks in a new order"),
    "repeats": ("repeats.old", "repeats.new", "60,000 lines, 40 different ones"),
    "sqlite": (SQLITE.format(3440000), SQLITE.format(3500000), "SQLite 3.44 to 3.50, one 9 MB file"),
    "linux": ("linux/a", "linux/b", "Linux 6.6 to 6.7, whole tree"),
}
REAL = ["sqlite", "linux"]
IN_A_ROW = 5
ONE_CORE = "bdiff on one core"  # as all the other programs
GROUPS = {"generated": [c for c in CASES if c not in REAL], "real": REAL}
MEGABYTE = 1 << 20
MAXRSS_UNIT = 1 if sys.platform == "darwin" else 1024
ENV = {**os.environ, "LC_ALL": "C", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1"}


def start(cmd, out, env=ENV):
    return os.posix_spawn(cmd[0], cmd, env, file_actions=[
        (os.POSIX_SPAWN_OPEN, 1, out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)])


def run(cmd, out, env=ENV):
    if os.path.exists(out): os.unlink(out)  # so that no program pays for clearing the last output
    begin = time.perf_counter()
    _, status, use = os.wait4(start(cmd, out, env), 0)
    wall = time.perf_counter() - begin
    return {"wall": wall, "cpu": use.ru_utime + use.ru_stime, "peak": use.ru_maxrss * MAXRSS_UNIT,
            "status": os.waitstatus_to_exitcode(status)}


def own_memory(cmd, out, env=ENV):
    """Measures the memory a run allocates, without the files it maps."""
    if sys.platform == "darwin":
        with open(out, "wb") as f: r = subprocess.run(["/usr/bin/time", "-l", *cmd], env=env, stdout=f, stderr=subprocess.PIPE, text=True)
        return next(int(l.split()[0]) for l in r.stderr.splitlines() if l.endswith("peak memory footprint"))
    pid, most = start(cmd, out, env), 0
    with open(f"/proc/{pid}/status", "rb", buffering=0) as f:
        while os.waitpid(pid, os.WNOHANG)[0] == 0:
            f.seek(0)
            for line in f.read(4096).splitlines():
                if line.startswith(b"RssAnon:"): most = max(most, int(line.split()[1]) * 1024)
    return most


def changed(out):
    n = 0
    with open(out, "rb") as f:
        for line in f:
            if line[:1] in (b"+", b"-") and line[:4] not in (b"--- ", b"+++ "): n += 1
    return n


def cpu_name():
    if sys.platform == "darwin": return subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
    lines = subprocess.check_output(["lscpu"], text=True).splitlines()
    found = {k.strip(): v.strip() for k, v in (l.split(":", 1) for l in lines if ":" in l)}
    return found.get("Model name", platform.machine())


def version(path):
    r = subprocess.run([path, "--version"], capture_output=True, text=True)
    lines = (r.stdout or r.stderr).splitlines()
    return next((l for l in lines if l.startswith("bdiff ")), lines[0])


def is_fastest(r, row):
    """Runs of one binary differ by up to 3% on the runners, so anything closer is a tie."""
    return r["wall"] <= 1.03 * min(x["wall"] for x in row.values())


def time_text(s): return f"{s * 1000:,.1f} ms" if s < 0.1 else f"{s * 1000:,.0f} ms" if s < 1 else f"{s:.2f} s"


def markdown(info, results):
    names = list(next(iter(results.values())))
    out = [f"{info['cpu']}, {info['system']}. Fastest of up to {info['runs']} runs.", ""]
    out += [f"- {n}: {v}" for n, v in info["versions"].items()] + [""]

    def table(title, cell):
        out.extend([f"### {title}", "", "| | " + " | ".join(names) + " |", "|:--|" + "--:|" * len(names)])
        for case, row in results.items():
            out.append(f"| {CASES[case][2]} | " + " | ".join(cell(row[n], row) for n in names) + " |")
        out.append("")

    def timed(r, row):
        text = time_text(r["wall"])
        if is_fastest(r, row): text = f"**{text}**"
        return text if r is row["bdiff"] else f"{text} ({r['wall'] / row['bdiff']['wall']:.1f}×)"

    table("Time", timed)
    if all(r["own"] is not None for row in results.values() for r in row.values()): table("Memory", lambda r, _: f"{r['own'] / MEGABYTE:,.1f} MB")
    table("Changed lines", lambda r, _: f"{r['lines']:,}")
    return "\n".join(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cases", nargs="*", default=[])
    p.add_argument("--runs", type=int, default=7)
    p.add_argument("--tool", action="append", default=[], help="another binary that takes -u and -ruN")
    p.add_argument("--algorithms", action="store_true", help="also run minimal, patience and histogram")
    p.add_argument("--no-rivals", action="store_true")
    p.add_argument("--report", type=Path, help="write report.md and results.json here")
    o = p.parse_args()
    cases = [c for name in o.cases or GROUPS for c in GROUPS.get(name, [name])]
    if "same" in cases and not (C / "same.new").exists(): shutil.copyfile(C / "few.old", C / "same.new")
    mine = str(ROOT.parent / "build/bdiff")
    programs = {"bdiff": mine}
    if not o.no_rivals: programs |= {ONE_CORE: mine, "GNU diff": shutil.which("diff"), "git diff": shutil.which("git")}
    programs |= {n: os.path.abspath(path) for n, path in (spec.split("=", 1) for spec in o.tool)}
    git = ["diff", "--no-index", "--no-color", "--no-ext-diff", "--no-renames"]
    in_memory = "/dev/shm" if os.path.isdir("/dev/shm") else None  # some programs stop early on /dev/null
    if o.report: o.report = o.report.absolute()
    envs = {ONE_CORE: {**ENV, "BLOOD_THREADS": "1"}}
    results = {}
    with tempfile.TemporaryDirectory(dir=in_memory) as tmp:
        os.chdir(tmp)
        out = tmp + "/out"
        for case in cases:
            old, new = (str(C / x) for x in CASES[case][:2])
            flags = ["-ruN"] if os.path.isdir(old) else ["-u"]
            tools = {n: [path, *(git if n == "git diff" else flags)] for n, path in programs.items()}
            if o.algorithms:
                for a in ("minimal", "patience", "histogram"):
                    tools[f"bdiff {a}"] = [*tools["bdiff"], f"--{a}"]
                    if not o.no_rivals: tools[f"git {a}"] = [*tools["git diff"], f"--diff-algorithm={a}"]
            best, spent = {}, dict.fromkeys(tools, 0)
            for i in range(0, o.runs, IN_A_ROW):
                for name, cmd in tools.items():
                    for k in range(i, min(i + IN_A_ROW, o.runs)):
                        if spent[name] > 10 and k >= 3: break  # a slow program gets fewer runs
                        r = run([*cmd, old, new], out, envs.get(name, ENV))
                        if r["status"] not in (0, 1): sys.exit(f"{name} failed on {case} with status {r['status']}")
                        spent[name] += r["wall"]
                        if k == 0: r["lines"] = changed(out)
                        if k == 0 or r["wall"] < best[name]["wall"]: best[name] = {**best.get(name, {}), **r}
            for name, cmd in tools.items(): best[name]["own"] = own_memory([*cmd, old, new], out, envs.get(name, ENV))
            results[case] = best
            print(case)
            for name, r in best.items():
                own = "" if r["own"] is None else f"{r['own'] / MEGABYTE:8.1f} MB own"
                print(f"  {name:18} {r['wall'] * 1000:9.1f} ms {r['cpu'] * 1000:9.1f} cpu {own} {r['peak'] / MEGABYTE:8.1f} MB peak"
                      f" {r['lines']:9} lines  {r['wall'] / best['bdiff']['wall']:6.2f}x", flush=True)
        os.chdir(ROOT)
    if o.report:
        info = {"cpu": cpu_name(), "system": f"{platform.system()} {platform.machine()}", "runs": o.runs,
                "versions": {n: version(path) for n, path in programs.items() if n != ONE_CORE}}
        o.report.mkdir(parents=True, exist_ok=True)
        (o.report / "report.md").write_text(markdown(info, results))
        (o.report / "results.json").write_text(json.dumps({**info, "results": results}, indent=1))


if __name__ == "__main__":
    main()
