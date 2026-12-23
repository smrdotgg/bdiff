#!/usr/bin/env python3
"""Puts the results of a Benchmark run into bench/results and the table in README.md.

  gh run download RUN -D DIR && bench/publish.py DIR

DIR holds one directory per job, bench-<machine>-<inputs>, each with the results.json that
bench/run.py --report writes. The README shows the machines that have a table in it.
"""
import json, sys
from pathlib import Path
from run import CASES, MEGABYTE, is_fastest, markdown, time_text

ROOT = Path(__file__).parent
PLATFORMS = {"ubuntu-24.04": "linux-x86_64", "ubuntu-24.04-arm": "linux-arm64", "macos-15": "macos-arm64",
             "macbook": "macbook-m4-pro"}
END = "<!-- end of table -->"


def readme_table(jobs):
    rows = ["| | bdiff | bdiff on one core | GNU diff | git diff | Blood's own bdiff | Memory: bdiff | GNU diff |", "|:--|--:|--:|--:|--:|--:|--:|--:|"]
    for job in jobs:
        for case, row in job["results"].items():
            times = [f"**{time_text(r['wall'])}**" if is_fastest(r, row) else time_text(r["wall"]) for r in row.values()]
            memory = [f"{row[n]['own'] / MEGABYTE:.1f} MB" for n in ("bdiff", "GNU diff")]
            rows.append(f"| {CASES[case][2]} | " + " | ".join(times + memory) + " |")
    return "\n".join(rows)


def main():
    found = Path(sys.argv[1])
    for runner, platform in PLATFORMS.items():
        files = [found / f"bench-{runner}-{inputs}/results.json" for inputs in ("generated", "real")]
        jobs = [json.loads(f.read_text()) for f in files if f.exists()]
        if not jobs: continue
        text = f"# {platform}\n\n" + "\n".join(markdown(j, j["results"]).replace("### ", "## ") for j in jobs)
        (ROOT / "results").mkdir(exist_ok=True)
        (ROOT / f"results/{platform}.md").write_text(text)
        readme, start = ROOT.parent / "README.md", f"<!-- table: {platform} -->"
        before, found_start, rest = readme.read_text().partition(start)
        if found_start:
            cpus = " and ".join(dict.fromkeys(j["cpu"] for j in jobs))
            table = f"{start}\n{readme_table(jobs)}\n\nMeasured on {cpus}.\n"
            readme.write_text(before + table + rest[rest.index(END):])


if __name__ == "__main__":
    main()
