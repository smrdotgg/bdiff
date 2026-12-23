# linux-arm64

Neoverse-N2, Linux aarch64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **22.3 ms** | 117 ms (5.2×) | 333 ms (14.9×) | 29.2 ms (1.3×) |
| 90 MB, 10 lines changed | **26.4 ms** | 817 ms (31.0×) | 1.93 s (73.2×) | 46.7 ms (1.8×) |
| 90 MB, 1% of lines changed | **47.3 ms** | 999 ms (21.1×) | 1.99 s (42.1×) | 68.6 ms (1.5×) |
| 12 MB, every other line changed | 50.1 ms | 116 ms (2.3×) | 276 ms (5.5×) | **46.2 ms** (0.9×) |
| 18 MB, nothing in common | 57.7 ms | 192 ms (3.3×) | 446 ms (7.7×) | **51.0 ms** (0.9×) |
| 12 MB, blocks in a new order | **35.1 ms** | 2.10 s (59.8×) | 806 ms (23.0×) | 1.66 s (47.2×) |
| 60,000 lines, 40 different ones | **27.2 ms** | 1.21 s (44.5×) | 216 ms (7.9×) | 972 ms (35.7×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 0.1 MB | 170.8 MB | 0.2 MB | 0.3 MB |
| 90 MB, 10 lines changed | 0.1 MB | 267.7 MB | 214.3 MB | 19.4 MB |
| 90 MB, 1% of lines changed | 1.5 MB | 290.6 MB | 221.6 MB | 25.7 MB |
| 12 MB, every other line changed | 17.7 MB | 40.2 MB | 34.0 MB | 16.0 MB |
| 18 MB, nothing in common | 11.7 MB | 65.7 MB | 59.8 MB | 15.7 MB |
| 12 MB, blocks in a new order | 5.0 MB | 40.0 MB | 29.1 MB | 20.8 MB |
| 60,000 lines, 40 different ones | 13.6 MB | 5.1 MB | 5.0 MB | 3.2 MB |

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

Neoverse-V3, Linux aarch64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **20.4 ms** | 87.6 ms (4.3×) | 153 ms (7.5×) | 22.6 ms (1.1×) |
| Linux 6.6 to 6.7, whole tree | **447 ms** | 2.30 s (5.1×) | 12.44 s (27.9×) | 1.25 s (2.8×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 8.1 MB | 36.3 MB | 30.9 MB | 20.3 MB |
| Linux 6.6 to 6.7, whole tree | 25.6 MB | 58.8 MB | 43.6 MB | 7.3 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,486 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
