# linux-arm64

Neoverse-N2, Linux aarch64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **21.5 ms** | 115 ms (5.3×) | 332 ms (15.4×) | 28.5 ms (1.3×) |
| 90 MB, 10 lines changed | **25.3 ms** | 668 ms (26.4×) | 1.83 s (72.1×) | 45.4 ms (1.8×) |
| 90 MB, 1% of lines changed | **42.2 ms** | 801 ms (19.0×) | 1.87 s (44.3×) | 64.9 ms (1.5×) |
| 12 MB, every other line changed | 47.4 ms | 97.3 ms (2.1×) | 255 ms (5.4×) | **44.7 ms** (0.9×) |
| 18 MB, nothing in common | 51.4 ms | 148 ms (2.9×) | 394 ms (7.7×) | **49.1 ms** (1.0×) |
| 12 MB, blocks in a new order | **33.9 ms** | 2.09 s (61.7×) | 795 ms (23.5×) | 1.66 s (48.8×) |
| 60,000 lines, 40 different ones | **29.7 ms** | 1.21 s (40.9×) | 216 ms (7.3×) | 972 ms (32.7×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 0.1 MB | 170.8 MB | 0.2 MB | 0.3 MB |
| 90 MB, 10 lines changed | 0.1 MB | 267.7 MB | 214.3 MB | 19.4 MB |
| 90 MB, 1% of lines changed | 1.5 MB | 290.6 MB | 221.6 MB | 25.7 MB |
| 12 MB, every other line changed | 15.3 MB | 40.2 MB | 34.0 MB | 16.0 MB |
| 18 MB, nothing in common | 10.5 MB | 65.7 MB | 59.8 MB | 15.7 MB |
| 12 MB, blocks in a new order | 5.0 MB | 40.0 MB | 29.1 MB | 20.8 MB |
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

Neoverse-V3, Linux aarch64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **21.1 ms** | 89.7 ms (4.2×) | 159 ms (7.5×) | 24.0 ms (1.1×) |
| Linux 6.6 to 6.7, whole tree | **478 ms** | 2.35 s (4.9×) | 12.60 s (26.4×) | 1.30 s (2.7×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 8.1 MB | 36.3 MB | 30.9 MB | 20.3 MB |
| Linux 6.6 to 6.7, whole tree | 27.9 MB | 58.8 MB | 43.6 MB | 7.3 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,486 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
