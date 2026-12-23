# linux-arm64

Neoverse-N2, Linux aarch64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | **7.8 ms** | 18.6 ms (2.4×) | 110 ms (14.1×) | 18.6 ms (2.4×) | 25.5 ms (3.3×) |
| 90 MB, 10 lines changed | **10.8 ms** | 23.7 ms (2.2×) | 705 ms (65.1×) | 1.21 s (111.5×) | 43.7 ms (4.0×) |
| 90 MB, 1% of lines changed | **21.8 ms** | 39.4 ms (1.8×) | 881 ms (40.4×) | 1.26 s (57.8×) | 64.5 ms (3.0×) |
| 12 MB, every other line changed | **20.9 ms** | 33.4 ms (1.6×) | 100 ms (4.8×) | 173 ms (8.3×) | 43.4 ms (2.1×) |
| 18 MB, nothing in common | **23.9 ms** | 33.4 ms (1.4×) | 158 ms (6.6×) | 278 ms (11.6×) | 44.8 ms (1.9×) |
| 12 MB, blocks in a new order | **22.7 ms** | 30.4 ms (1.3×) | 2.09 s (91.9×) | 712 ms (31.3×) | 1.65 s (72.7×) |
| 60,000 lines, 40 different ones | **31.0 ms** | **31.4 ms** (1.0×) | 1.21 s (39.1×) | 215 ms (6.9×) | 971 ms (31.3×) |

## Memory

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | 2.1 MB | 0.5 MB | 170.8 MB | 0.2 MB | 0.3 MB |
| 90 MB, 10 lines changed | 2.9 MB | 0.3 MB | 267.7 MB | 214.3 MB | 19.4 MB |
| 90 MB, 1% of lines changed | 12.4 MB | 1.5 MB | 290.6 MB | 221.6 MB | 25.7 MB |
| 12 MB, every other line changed | 23.9 MB | 11.5 MB | 40.2 MB | 34.0 MB | 16.0 MB |
| 18 MB, nothing in common | 27.8 MB | 8.5 MB | 65.7 MB | 59.8 MB | 15.7 MB |
| 12 MB, blocks in a new order | 26.3 MB | 11.8 MB | 40.0 MB | 29.1 MB | 20.8 MB |
| 60,000 lines, 40 different ones | 16.4 MB | 14.7 MB | 5.1 MB | 5.0 MB | 3.2 MB |

## Changed lines

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | 0 | 0 | 0 | 0 | 0 |
| 90 MB, 10 lines changed | 20 | 20 | 20 | 20 | 20 |
| 90 MB, 1% of lines changed | 20,200 | 20,200 | 20,200 | 20,200 | 20,200 |
| 12 MB, every other line changed | 200,338 | 200,338 | 200,338 | 200,338 | 200,338 |
| 18 MB, nothing in common | 600,000 | 600,000 | 600,000 | 600,000 | 600,000 |
| 12 MB, blocks in a new order | 378,400 | 378,400 | 395,792 | 398,672 | 384,800 |
| 60,000 lines, 40 different ones | 87,504 | 87,504 | 87,614 | 88,582 | 87,614 |

Neoverse-N2, Linux aarch64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **9.2 ms** | 20.2 ms (2.2×) | 138 ms (14.9×) | 128 ms (13.9×) | 31.9 ms (3.5×) |
| Linux 6.6 to 6.7, whole tree | **519 ms** | 1.49 s (2.9×) | 2.63 s (5.1×) | 6.10 s (11.8×) | 1.57 s (3.0×) |

## Memory

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 9.4 MB | 3.8 MB | 36.3 MB | 30.9 MB | 20.3 MB |
| Linux 6.6 to 6.7, whole tree | 38.0 MB | 14.7 MB | 58.8 MB | 43.6 MB | 7.3 MB |

## Changed lines

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,482 | 30,482 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
