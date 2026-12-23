# bdiff

A fast `diff`, written in [Blood](https://blood-lang.org). It compares files and directory trees
and prints the same unified and normal formats as GNU diff, so `patch`, editors and review tools
read its output.

## Install

Linux (x86-64, arm64) and macOS (Apple silicon):

```sh
curl -fsSL https://raw.githubusercontent.com/smrdotgg/bdiff/main/install.sh | sh
```

This checks the download against its checksum and puts `bdiff` in `~/.local/bin`. Set `BDIFF_DIR`
to install somewhere else and `BDIFF_VERSION` to pick a release. You can also take an archive from
the [releases page](https://github.com/smrdotgg/bdiff/releases) yourself. The Linux builds need
glibc 2.34 or later (Ubuntu 22.04, Debian 12, Fedora 35, RHEL 9).

## Benchmarks

<!-- benchmark table -->
| | bdiff | GNU diff | git diff | Blood's own bdiff | Memory: bdiff | GNU diff |
|:--|--:|--:|--:|--:|--:|--:|
| 90 MB, equal | **17.0 ms** | 142 ms | 161 ms | **17.0 ms** | 0.1 MB | 170.8 MB |
| 90 MB, 10 lines changed | **22.0 ms** | 546 ms | 1.31 s | 39.0 ms | 0.1 MB | 267.7 MB |
| 90 MB, 1% of lines changed | **38.0 ms** | 691 ms | 1.37 s | 62.7 ms | 1.5 MB | 290.6 MB |
| 12 MB, every other line changed | 45.7 ms | 84.3 ms | 186 ms | **43.7 ms** | 17.7 MB | 40.2 MB |
| 18 MB, nothing in common | 51.0 ms | 155 ms | 337 ms | **47.8 ms** | 11.7 MB | 65.7 MB |
| 12 MB, blocks in a new order | **31.9 ms** | 1.80 s | 711 ms | 1.29 s | 5.0 MB | 40.1 MB |
| 60,000 lines, 40 different ones | **27.4 ms** | 1.07 s | 218 ms | 803 ms | 13.6 MB | 5.1 MB |
| SQLite 3.44 to 3.50, one 9 MB file | **21.2 ms** | 91.1 ms | 118 ms | 28.2 ms | 8.1 MB | 36.3 MB |
| Linux 6.6 to 6.7, whole tree | **604 ms** | 2.61 s | 11.19 s | 1.75 s | 24.6 MB | 58.8 MB |

Measured on AMD EPYC 9V74 80-Core Processor and AMD EPYC 9V45 96-Core Processor.
<!-- end of benchmark table -->

Every program wrote a unified diff to a file in memory. The numbers are the fastest of 11 runs on
GitHub's hosted runners, which are shared machines; the best time and any within 3% of it are bold.
"Memory" is what a program allocates. bdiff maps large files instead of copying them.

[Blood's own bdiff](https://github.com/anomalyco/blood/tree/v0.0.19/apps/bdiff) is a separate
program from the Blood repository.

- All results, with diff sizes: [Linux x86-64](bench/results/linux-x86_64.md),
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
| `-u`, `-U N`, `--unified[=N]` | unified format with N lines of context (3) |
| `-r`, `-N`, `-a` | compare subdirectories, treat absent files as empty, treat all files as text |
| `-q`, `-s` | only report which files differ, or which are the same |
| `--label NAME`, `--color[=WHEN]` | name the files, color the output |
| `-d`, `--patience`, `--histogram` | choose another algorithm, as in git |

`bdiff --help` lists the rest. The exit status is 0 for no differences, 1 for some and 2 for trouble.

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

[`tests/parity.py`](tests/parity.py) runs on every push on Linux and macOS. It checks that

- 1,700 fixed cases (formats, options, missing newlines, binary files, odd names, links, special
  files, errors) give the same bytes and exit status as GNU diff 3.10 (names that GNU diff quotes
  differently on other processors are checked on x86-64 only);
- thousands of random edits, with every algorithm, rebuild the new file byte for byte through GNU
  `patch`;
- `--minimal` never writes a longer diff than `diff --minimal`.

What differs:

- When several diffs of the same files are equally good, bdiff may pick another one than GNU diff.
- Options that ignore case or white space, exclude files, or write context, side-by-side, `ed` or
  RCS output are not there yet. bdiff says so and exits with status 2.
- Directory entries are sorted by byte value, whatever the locale, as GNU diff does with `LC_ALL=C`.
- A large file must not shrink while bdiff reads it, because it is mapped.

## Build from source

You need [Blood 0.0.19](https://github.com/anomalyco/blood/releases/tag/v0.0.19), Clang 16 or later
and, on Linux, lld.

```sh
blood build -o build/bdiff
blood test
python3 tests/parity.py   # needs GNU diff 3.10 and GNU patch
```

## License

[MIT](LICENSE)
