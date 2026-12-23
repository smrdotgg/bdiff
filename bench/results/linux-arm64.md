# linux-arm64

Neoverse-N2, Linux aarch64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **8.1 ms** | 114 ms (14.0×) | 331 ms (40.9×) | 27.5 ms (3.4×) |
| 90 MB, 10 lines changed | **13.1 ms** | 558 ms (42.7×) | 1.78 s (135.9×) | 45.1 ms (3.4×) |
| 90 MB, 1% of lines changed | **22.1 ms** | 709 ms (32.0×) | 1.81 s (81.7×) | 62.6 ms (2.8×) |
| 12 MB, every other line changed | **19.9 ms** | 92.7 ms (4.7×) | 250 ms (12.6×) | 40.3 ms (2.0×) |
| 18 MB, nothing in common | **23.9 ms** | 136 ms (5.7×) | 379 ms (15.8×) | 42.7 ms (1.8×) |
| 12 MB, blocks in a new order | **24.2 ms** | 2.09 s (86.3×) | 790 ms (32.7×) | 1.65 s (68.2×) |
| 60,000 lines, 40 different ones | **29.6 ms** | 1.21 s (40.9×) | 215 ms (7.3×) | 971 ms (32.8×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 2.7 MB | 170.8 MB | 0.2 MB | 0.3 MB |
| 90 MB, 10 lines changed | 2.9 MB | 267.7 MB | 214.3 MB | 19.4 MB |
| 90 MB, 1% of lines changed | 7.9 MB | 290.6 MB | 221.6 MB | 25.7 MB |
| 12 MB, every other line changed | 28.6 MB | 40.2 MB | 34.0 MB | 16.0 MB |
| 18 MB, nothing in common | 33.0 MB | 65.7 MB | 59.8 MB | 15.7 MB |
| 12 MB, blocks in a new order | 30.2 MB | 40.0 MB | 29.1 MB | 20.8 MB |
| 60,000 lines, 40 different ones | 16.2 MB | 5.1 MB | 5.0 MB | 3.2 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 0 | 0 | 0 | 0 |
| 90 MB, 10 lines changed | 20 | 20 | 20 | 20 |
| 90 MB, 1% of lines changed | 20,200 | 20,200 | 20,200 | 20,200 |
| 12 MB, every other line changed | 200,338 | 200,338 | 200,338 | 200,338 |
| 18 MB, nothing in common | 600,000 | 600,000 | 600,000 | 600,000 |
| 12 MB, blocks in a new order | 378,400 | 395,792 | 398,672 | 384,800 |
| 60,000 lines, 40 different ones | 87,504 | 87,614 | 88,582 | 87,614 |

Neoverse-N2, Linux aarch64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **11.4 ms** | 134 ms (11.7×) | 185 ms (16.2×) | 30.9 ms (2.7×) |
| Linux 6.6 to 6.7, whole tree | **519 ms** | 2.61 s (5.0×) | 14.31 s (27.6×) | 1.56 s (3.0×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 10.6 MB | 36.3 MB | 30.9 MB | 20.3 MB |
| Linux 6.6 to 6.7, whole tree | 42.0 MB | 58.8 MB | 43.6 MB | 7.3 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,482 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
