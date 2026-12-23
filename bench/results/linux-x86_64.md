# linux-x86_64

AMD EPYC 7763 64-Core Processor, Linux x86_64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 17.5 ms | 210 ms (12.0×) | 179 ms (10.2×) | **16.5 ms** (0.9×) |
| 90 MB, 10 lines changed | **22.1 ms** | 625 ms (28.3×) | 1.40 s (63.4×) | 41.3 ms (1.9×) |
| 90 MB, 1% of lines changed | **40.3 ms** | 755 ms (18.7×) | 1.48 s (36.7×) | 66.5 ms (1.7×) |
| 12 MB, every other line changed | **51.9 ms** | 101 ms (1.9×) | 218 ms (4.2×) | **50.9 ms** (1.0×) |
| 18 MB, nothing in common | **51.1 ms** | 158 ms (3.1×) | 339 ms (6.6×) | 54.3 ms (1.1×) |
| 12 MB, blocks in a new order | **36.1 ms** | 2.02 s (56.1×) | 829 ms (23.0×) | 1.51 s (41.8×) |
| 60,000 lines, 40 different ones | **35.3 ms** | 1.21 s (34.2×) | 266 ms (7.5×) | 928 ms (26.3×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 0.1 MB | 170.8 MB | 0.3 MB | 0.3 MB |
| 90 MB, 10 lines changed | 0.1 MB | 267.7 MB | 214.3 MB | 19.5 MB |
| 90 MB, 1% of lines changed | 1.5 MB | 290.6 MB | 221.6 MB | 25.7 MB |
| 12 MB, every other line changed | 15.4 MB | 40.2 MB | 34.1 MB | 16.0 MB |
| 18 MB, nothing in common | 10.5 MB | 65.7 MB | 59.8 MB | 15.7 MB |
| 12 MB, blocks in a new order | 5.0 MB | 40.1 MB | 29.1 MB | 20.8 MB |
| 60,000 lines, 40 different ones | 15.6 MB | 5.1 MB | 5.0 MB | 3.2 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 0 | 0 | 0 | 0 |
| 90 MB, 10 lines changed | 20 | 20 | 20 | 20 |
| 90 MB, 1% of lines changed | 20,200 | 20,200 | 20,200 | 20,200 |
| 12 MB, every other line changed | 200,338 | 200,338 | 200,338 | 200,338 |
| 18 MB, nothing in common | 600,000 | 600,000 | 600,000 | 600,000 |
| 12 MB, blocks in a new order | 380,000 | 395,792 | 398,672 | 384,800 |
| 60,000 lines, 40 different ones | 87,504 | 87,614 | 88,582 | 87,614 |

INTEL(R) XEON(R) PLATINUM 8573C, Linux x86_64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **30.5 ms** | 117 ms (3.8×) | 204 ms (6.7×) | 36.8 ms (1.2×) |
| Linux 6.6 to 6.7, whole tree | **671 ms** | 2.82 s (4.2×) | 15.26 s (22.8×) | 1.49 s (2.2×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 8.1 MB | 36.3 MB | 30.9 MB | 20.3 MB |
| Linux 6.6 to 6.7, whole tree | 28.0 MB | 58.8 MB | 43.7 MB | 7.3 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,486 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
