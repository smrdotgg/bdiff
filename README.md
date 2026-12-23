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
| | bdiff | GNU diff | git diff | Blood's own bdiff | Memory: bdiff | GNU diff |
|:--|--:|--:|--:|--:|--:|--:|
| 90 MB, equal | **10.8 ms** | 46.8 ms | 148 ms | 11.9 ms | 1.3 MB | 172.0 MB |
| 90 MB, 10 lines changed | **10.9 ms** | 200 ms | 802 ms | 16.6 ms | 1.5 MB | 328.4 MB |
| 90 MB, 1% of lines changed | **20.6 ms** | 259 ms | 794 ms | 24.7 ms | 3.1 MB | 355.2 MB |
| 12 MB, every other line changed | 21.5 ms | 45.7 ms | 143 ms | **20.1 ms** | 17.4 MB | 51.7 MB |
| 18 MB, nothing in common | 20.5 ms | 64.3 ms | 226 ms | **16.7 ms** | 11.7 MB | 77.5 MB |
| 12 MB, blocks in a new order | **14.9 ms** | 857 ms | 400 ms | 744 ms | 7.4 MB | 49.7 MB |
| 60,000 lines, 40 different ones | **14.8 ms** | 591 ms | 118 ms | 503 ms | 18.0 MB | 7.1 MB |
| SQLite 3.44 to 3.50, one 9 MB file | **14.6 ms** | 51.5 ms | 90.7 ms | 15.1 ms | 10.3 MB | 44.3 MB |
| Linux 6.6 to 6.7, whole tree | **3.63 s** | 5.52 s | 15.03 s | 4.61 s | 39.7 MB | 173.1 MB |

Measured on Apple M4 Pro.
<!-- end of table -->

### Linux, GitHub runner

<!-- table: linux-x86_64 -->
| | bdiff | GNU diff | git diff | Blood's own bdiff | Memory: bdiff | GNU diff |
|:--|--:|--:|--:|--:|--:|--:|
| 90 MB, equal | 17.5 ms | 210 ms | 179 ms | **16.5 ms** | 0.1 MB | 170.8 MB |
| 90 MB, 10 lines changed | **22.1 ms** | 625 ms | 1.40 s | 41.3 ms | 0.1 MB | 267.7 MB |
| 90 MB, 1% of lines changed | **40.3 ms** | 755 ms | 1.48 s | 66.5 ms | 1.5 MB | 290.6 MB |
| 12 MB, every other line changed | **51.9 ms** | 101 ms | 218 ms | **50.9 ms** | 15.4 MB | 40.2 MB |
| 18 MB, nothing in common | **51.1 ms** | 158 ms | 339 ms | 54.3 ms | 10.5 MB | 65.7 MB |
| 12 MB, blocks in a new order | **36.1 ms** | 2.02 s | 829 ms | 1.51 s | 5.0 MB | 40.1 MB |
| 60,000 lines, 40 different ones | **35.3 ms** | 1.21 s | 266 ms | 928 ms | 15.6 MB | 5.1 MB |
| SQLite 3.44 to 3.50, one 9 MB file | **30.5 ms** | 117 ms | 204 ms | 36.8 ms | 8.1 MB | 36.3 MB |
| Linux 6.6 to 6.7, whole tree | **671 ms** | 2.82 s | 15.26 s | 1.49 s | 28.0 MB | 58.8 MB |

Measured on AMD EPYC 7763 64-Core Processor and INTEL(R) XEON(R) PLATINUM 8573C.
<!-- end of table -->

### Notes

Every program wrote a unified diff to a file, in memory on Linux and on the SSD on the Mac. The
numbers are the fastest of 41 runs on the Mac and 11 on GitHub's runners, which are shared machines.
Programs that need long for a case get fewer runs. The best time and any within 3% of it are bold.

"Memory" is what a program allocates. bdiff maps large files instead of copying them. The tree case
uses all cores, 12 on the Mac and 4 on the runner, and everything else runs on one. The Mac's disk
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

1. Files of 256 KB and more are mapped. SIMD comparison skips what the two have in common at the
   start and the end.
2. The rest is first searched directly over the bytes with Myers' algorithm, one edit at a time.
   This needs no table of lines, so two large files with few changes cost little more than reading
   them once.
3. Where the files differ too much for that, bdiff hashes a window of lines, starting at 1 MB so that
   its table fits in the processor's cache. After a long run of equal lines it goes back to step 2.
4. Within a window, a bidirectional Myers search handles small changes and a bit-parallel table
   handles dense ones. Rewrites too large for a table are split at lines, or runs of lines, that occur
   once in each file, or else crossed with overlapping tables.
5. Equal hashes are never trusted. Lines count as unchanged only after their bytes compare equal, so
   a collision can make a diff longer but not wrong.
6. Directories are compared on all cores, and the output keeps its order. `BLOOD_THREADS=1` turns
   that off.

## Compared with GNU diff

These tests run on every push:

- [`tests/options.py`](tests/options.py) gives bdiff and GNU diff 3.10 the same files and options, 2,600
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

What differs:

- **Which lines of a change are kept.** Often several diffs of the same files are equally good, and
  bdiff may pick another one than GNU diff. Between Linux 6.6 and 6.7, 92.5% of the 1,369 changed files
  give the same bytes, and in all, bdiff's diff has 0.2% fewer changed lines. Every one of them applies
  with `patch`, but a test that stores the exact output of GNU diff may need its file updated.
- `diff --version` and `--help` print their own text. The first line of the version still names GNU
  diffutils and ends in 3.10, for scripts that look there.
- Messages are in English and directory entries are sorted by byte value, whatever the locale. GNU
  diff does that with `LC_ALL=C`. Characters are read as UTF-8 or, in other locales, as bytes.
- Regular expressions with `\b`, `\<` or the like in a group that repeats, such as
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
```

## License

[MIT](LICENSE)
