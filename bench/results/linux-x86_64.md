# linux-x86_64

AMD EPYC 9V74 80-Core Processor, Linux x86_64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | **7.7 ms** | 17.6 ms (2.3×) | 135 ms (17.6×) | 17.3 ms (2.2×) | 17.4 ms (2.3×) |
| 90 MB, 10 lines changed | **10.1 ms** | 22.1 ms (2.2×) | 610 ms (60.5×) | 1.07 s (106.4×) | 39.5 ms (3.9×) |
| 90 MB, 1% of lines changed | **24.9 ms** | 41.8 ms (1.7×) | 759 ms (30.5×) | 1.12 s (44.9×) | 61.8 ms (2.5×) |
| 12 MB, every other line changed | **23.7 ms** | 31.6 ms (1.3×) | 81.8 ms (3.4×) | 150 ms (6.3×) | 42.5 ms (1.8×) |
| 18 MB, nothing in common | **25.7 ms** | 32.0 ms (1.2×) | 121 ms (4.7×) | 240 ms (9.3×) | 41.0 ms (1.6×) |
| 12 MB, blocks in a new order | **23.4 ms** | 28.9 ms (1.2×) | 1.79 s (76.5×) | 653 ms (27.9×) | 1.28 s (54.7×) |
| 60,000 lines, 40 different ones | **23.7 ms** | **23.7 ms** (1.0×) | 1.07 s (45.1×) | 217 ms (9.2×) | 802 ms (33.8×) |

## Memory

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | 2.1 MB | 0.5 MB | 170.8 MB | 0.2 MB | 0.3 MB |
| 90 MB, 10 lines changed | 2.9 MB | 1.0 MB | 267.7 MB | 214.3 MB | 19.5 MB |
| 90 MB, 1% of lines changed | 10.4 MB | 2.3 MB | 290.6 MB | 221.6 MB | 25.7 MB |
| 12 MB, every other line changed | 26.3 MB | 11.5 MB | 40.2 MB | 34.0 MB | 16.0 MB |
| 18 MB, nothing in common | 31.5 MB | 8.5 MB | 65.7 MB | 59.8 MB | 15.7 MB |
| 12 MB, blocks in a new order | 27.0 MB | 11.8 MB | 40.1 MB | 29.1 MB | 20.8 MB |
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

Intel(R) Xeon(R) 6975P-C, Linux x86_64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **9.2 ms** | 16.2 ms (1.8×) | 86.1 ms (9.3×) | 90.5 ms (9.8×) | 24.7 ms (2.7×) |
| Linux 6.6 to 6.7, whole tree | **505 ms** | 1.14 s (2.2×) | 2.17 s (4.3×) | 4.22 s (8.3×) | 1.19 s (2.4×) |

## Memory

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 9.2 MB | 3.3 MB | 36.3 MB | 30.9 MB | 20.3 MB |
| Linux 6.6 to 6.7, whole tree | 32.7 MB | 14.7 MB | 58.8 MB | 43.6 MB | 7.3 MB |

## Changed lines

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,482 | 30,482 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
