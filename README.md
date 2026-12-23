# bdiff

A fast `diff`, written in [Blood](https://blood-lang.org), that can take the place of GNU diff. It has
all of GNU diff's options and output formats, so scripts, `patch`, `sdiff`, `diff3`, editors and
packaging tools work with it unchanged.

## Install

Linux (x86-64, arm64) and macOS (Apple silicon):

```sh
curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | sh
```

This checks the download against its checksum and puts `bdiff` in `~/.local/bin`. Set `BDIFF_DIR`
to install somewhere else and `BDIFF_VERSION` to pick a release. You can also take an archive from
the [releases page](https://github.com/smrdotgg/bdiff/releases) yourself. The Linux builds need
glibc 2.34 or later (Ubuntu 22.04, Debian 12, Fedora 35, RHEL 9).

### Use it as `diff`

To have programs that call `diff` run bdiff, install it under that name too:

```sh
curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | BDIFF_AS_DIFF=1 sh
```

This adds a link `~/.local/bin/diff`, which works wherever that directory comes before `/usr/bin` in
`PATH`. The system's own `diff` stays as it is. To undo it, run `rm ~/.local/bin/diff`.

## Benchmarks

### MacBook Pro, M4 Pro

<!-- table: macbook-m4-pro -->
| | bdiff | bdiff on one core | GNU diff | git diff | Blood's own bdiff | Memory: bdiff | GNU diff |
|:--|--:|--:|--:|--:|--:|--:|--:|
| 90 MB, equal | **3.7 ms** | 5.9 ms | 45.4 ms | 14.7 ms | 11.5 ms | 7.8 MB | 172.0 MB |
| 90 MB, 10 lines changed | **4.9 ms** | 6.4 ms | 190 ms | 465 ms | 15.7 ms | 8.5 MB | 328.4 MB |
| 90 MB, 1% of lines changed | **8.9 ms** | 12.4 ms | 246 ms | 497 ms | 23.5 ms | 24.2 MB | 355.2 MB |
| 12 MB, every other line changed | **8.0 ms** | 11.2 ms | 51.4 ms | 109 ms | 19.3 ms | 36.1 MB | 51.7 MB |
| 18 MB, nothing in common | **8.9 ms** | 11.4 ms | 76.5 ms | 178 ms | 15.6 ms | 34.8 MB | 77.5 MB |
| 12 MB, blocks in a new order | **8.6 ms** | 10.1 ms | 850 ms | 364 ms | 731 ms | 38.5 MB | 49.7 MB |
| 60,000 lines, 40 different ones | **10.9 ms** | **10.9 ms** | 574 ms | 119 ms | 485 ms | 19.9 MB | 7.1 MB |
| SQLite 3.44 to 3.50, one 9 MB file | **4.8 ms** | 10.3 ms | 51.0 ms | 61.9 ms | 14.3 ms | 15.8 MB | 44.3 MB |
| Linux 6.6 to 6.7, whole tree | **1.33 s** | 3.18 s | 4.20 s | 5.88 s | 3.35 s | 47.7 MB | 168.8 MB |

Measured on Apple M4 Pro.
<!-- end of table -->

### Linux, GitHub runner

<!-- table: linux-x86_64 -->
| | bdiff | bdiff on one core | GNU diff | git diff | Blood's own bdiff | Memory: bdiff | GNU diff |
|:--|--:|--:|--:|--:|--:|--:|--:|
| 90 MB, equal | **7.7 ms** | 17.6 ms | 135 ms | 17.3 ms | 17.4 ms | 2.1 MB | 170.8 MB |
| 90 MB, 10 lines changed | **10.1 ms** | 22.1 ms | 610 ms | 1.07 s | 39.5 ms | 2.9 MB | 267.7 MB |
| 90 MB, 1% of lines changed | **24.9 ms** | 41.8 ms | 759 ms | 1.12 s | 61.8 ms | 10.4 MB | 290.6 MB |
| 12 MB, every other line changed | **23.7 ms** | 31.6 ms | 81.8 ms | 150 ms | 42.5 ms | 26.3 MB | 40.2 MB |
| 18 MB, nothing in common | **25.7 ms** | 32.0 ms | 121 ms | 240 ms | 41.0 ms | 31.5 MB | 65.7 MB |
| 12 MB, blocks in a new order | **23.4 ms** | 28.9 ms | 1.79 s | 653 ms | 1.28 s | 27.0 MB | 40.1 MB |
| 60,000 lines, 40 different ones | **23.7 ms** | **23.7 ms** | 1.07 s | 217 ms | 802 ms | 16.4 MB | 5.1 MB |
| SQLite 3.44 to 3.50, one 9 MB file | **9.2 ms** | 16.2 ms | 86.1 ms | 90.5 ms | 24.7 ms | 9.2 MB | 36.3 MB |
| Linux 6.6 to 6.7, whole tree | **505 ms** | 1.14 s | 2.17 s | 4.22 s | 1.19 s | 32.7 MB | 58.8 MB |

Measured on AMD EPYC 9V74 80-Core Processor and Intel(R) Xeon(R) 6975P-C.
<!-- end of table -->

### Notes

Every program wrote a unified diff to a file, in memory on Linux and on the SSD on the Mac. The
numbers are the fastest of 20 runs on the Mac, 10 for SQLite and Linux, and 15 on GitHub's runners,
which are shared machines. Programs that need long for a case get fewer runs. The best time and any
within 3% of it are bold.

bdiff uses all cores for large files and trees, 12 on the Mac and 4 on the runner. The other programs use
one, so bdiff was also timed on one core, with `BLOOD_THREADS=1`. `git diff --no-index` ran outside of any
repository, where it does less work. Earlier versions of this page had slower times for it, from inside one.

"Memory" is what a program allocates. bdiff maps large files instead of copying them. The Mac's disk
ignores case in file names, so its Linux trees lack the few files whose names differ only in case.

[Blood's own bdiff](https://github.com/anomalyco/blood/tree/v0.0.19/apps/bdiff) is a separate
program from the Blood repository.

- All results, with diff sizes: [MacBook Pro](bench/results/macbook-m4-pro.md),
  [Linux x86-64](bench/results/linux-x86_64.md),
  [Linux arm64](bench/results/linux-arm64.md), [macOS arm64](bench/results/macos-arm64.md)
- Run them yourself: `bench/corpus.py && bench/fetch.sh && bench/run.py`

## Usage

```sh
bdiff old.txt new.txt            # normal format
bdiff -u old.txt new.txt         # unified format
bdiff -ruN old/ new/ > my.patch  # whole trees
patch -p1 < my.patch
```

| Option | |
|:--|:--|
| `-u`, `-c`, `-y`, `-e`, `-n`, `-D NAME` | unified, context, side-by-side, `ed`, RCS or merged `#ifdef` output |
| `--line-format`, `--changed-group-format`, … | output of your own |
| `-i`, `-b`, `-w`, `-Z`, `-E`, `-B`, `-I RE` | ignore case, white space, blank lines, lines that match |
| `-r`, `-N`, `-a` | compare subdirectories, treat absent files as empty, treat all files as text |
| `-x PATTERN`, `-X FILE`, `-S FILE` | leave out files, start in the middle |
| `-q`, `-s` | only report which files differ, or which are the same |
| `-p`, `-F RE`, `--label NAME`, `--color[=WHEN]` | show the function, name the files, color the output |
| `-d`, `--patience`, `--histogram` | choose another algorithm, as in git |

All options of GNU diff 3.10 work, also shortened (`--rec`), and `bdiff --help` lists them. The last
two are bdiff's own. The exit status is 0 for no differences, 1 for some and 2 for trouble.

## How it works

1. Two files of the same size, 1 MB or more, are first read on several cores to see if they are equal.
   On one core, bdiff times a few ways to read them on the first bytes and goes on with the fastest.
   Files of 256 KB and more are then mapped. SIMD comparison skips what the two have in common at the
   start and the end.
2. In large files, bdiff takes lines at regular distances in the old one and looks for them in the new
   one, on several cores. Where both files then go on the same for 12 KB, that stretch needs no second
   comparison, and a search can start behind it. So several cores search at once, and their parts
   join without a seam.
3. Each search goes directly over the bytes with Myers' algorithm, one edit at a time. This needs no
   table of lines, so two large files with few changes cost little more than reading them once.
4. Where the files differ too much for that, bdiff hashes a window of lines, starting at 1 MB so that
   its table fits in the processor's cache. After a long run of equal lines it goes back to step 3.
   Several cores share the work on a large window.
5. Within a window, a bidirectional Myers search handles small changes and a bit-parallel table
   handles dense ones. Rewrites too large for a table are split at lines, or runs of lines, that occur
   once in each file, or else crossed with overlapping tables.
6. Equal hashes are never trusted. Lines count as unchanged only after their bytes compare equal, so
   a collision can make a diff longer but not wrong.
7. All cores also compare directories and format large diffs. The output keeps its order and never
   depends on the number of cores. `BLOOD_THREADS=1` keeps bdiff to one.

## Compared with GNU diff

These tests run on every push:

- [`tests/options.py`](tests/options.py) gives bdiff and GNU diff 3.10 the same files and options, 2,700
  fixed command lines and thousands of random ones. Output, error messages and exit status must be the
  same byte for byte. The files are made so that only one shortest diff exists.
- [`tests/workflows.py`](tests/workflows.py) runs programs that call `diff`, once with each: `patch`, `ed`,
  `sdiff`, `diff3`, `git difftool` and `git mergetool`, `vim -d`, `dpkg-source`, `quilt`, `colordiff`, RCS,
  `diffstat`, Emacs, patchutils and shell idioms. Their output and the files they leave must be the same.
- [`tests/parity.py`](tests/parity.py) covers odd names, links, special files, unreadable files and
  binary files, and rebuilds files from thousands of random edits through GNU `patch`. `--minimal` must
  never write a longer diff than `diff --minimal`.
- [`tests/parallel.py`](tests/parallel.py) compares files of several megabytes with 1, 3 and 8 tasks. The
  output must be the same each time, and GNU `patch` must rebuild the new file from it.
- [`tests/shapes.py`](tests/shapes.py) compares files of odd shapes, such as a very long line among short
  ones or blocks that repeat. Every diff must rebuild the new file.

What differs:

- **Which lines of a change are kept.** Often several diffs of the same files are equally good, and
  bdiff may pick another one than GNU diff. Between Linux 6.6 and 6.7, 92.5% of the 1,369 changed files
  give the same bytes, and in all, bdiff's diff has 0.2% fewer changed lines. Every one of them applies
  with `patch`, but a test that stores the exact output of GNU diff may need its file updated.
- `diff --version` and `--help` print their own text. The first line of the version still names GNU
  diffutils and ends in 3.10, for scripts that look there.
- Messages are in English and directory entries are sorted by byte value, whatever the locale. GNU
  diff does that with `LC_ALL=C`. Characters are read as UTF-8 or, in other locales, as bytes.
- Regular expressions with `^`, `\b` or the like in a group that repeats, such as
  `\(.\(a\)*\b.\?\)\{2,\}`, can match too much in GNU diff, because of a bug in the C library.
- A large file must not shrink while bdiff reads it, because it is mapped.
- `cmp`, `diff3` and `sdiff` are programs of their own and not part of bdiff.

## Build from source

You need [Blood 0.0.19](https://github.com/anomalyco/blood/releases/tag/v0.0.19), Clang 16 or later
and, on Linux, lld.

```sh
blood build -o build/bdiff
blood test
python3 tests/options.py    # these need GNU diff 3.10 and GNU patch
python3 tests/workflows.py
python3 tests/parity.py
python3 tests/parallel.py
python3 tests/shapes.py
```

## License

[MIT](LICENSE)
