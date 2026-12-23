# linux-x86_64

AMD EPYC 9V74 80-Core Processor, Linux x86_64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **9.5 ms** | 140 ms (14.7×) | 163 ms (17.1×) | 19.1 ms (2.0×) |
| 90 MB, 10 lines changed | **12.0 ms** | 749 ms (62.1×) | 1.44 s (119.8×) | 41.2 ms (3.4×) |
| 90 MB, 1% of lines changed | **26.6 ms** | 914 ms (34.4×) | 1.48 s (55.7×) | 65.6 ms (2.5×) |
| 12 MB, every other line changed | **26.2 ms** | 112 ms (4.3×) | 221 ms (8.4×) | 44.7 ms (1.7×) |
| 18 MB, nothing in common | **29.9 ms** | 152 ms (5.1×) | 346 ms (11.6×) | 46.2 ms (1.5×) |
| 12 MB, blocks in a new order | **27.5 ms** | 1.81 s (65.8×) | 703 ms (25.6×) | 1.29 s (46.9×) |
| 60,000 lines, 40 different ones | **30.4 ms** | 1.07 s (35.3×) | 219 ms (7.2×) | 802 ms (26.4×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 2.7 MB | 170.8 MB | 0.3 MB | 0.3 MB |
| 90 MB, 10 lines changed | 2.9 MB | 267.7 MB | 214.3 MB | 19.5 MB |
| 90 MB, 1% of lines changed | 7.6 MB | 290.6 MB | 221.6 MB | 25.7 MB |
| 12 MB, every other line changed | 23.9 MB | 40.2 MB | 34.1 MB | 16.0 MB |
| 18 MB, nothing in common | 34.7 MB | 65.7 MB | 59.8 MB | 15.7 MB |
| 12 MB, blocks in a new order | 30.4 MB | 40.1 MB | 29.1 MB | 20.8 MB |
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

AMD EPYC 9V74 80-Core Processor, Linux x86_64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **15.2 ms** | 115 ms (7.6×) | 153 ms (10.0×) | 33.0 ms (2.2×) |
| Linux 6.6 to 6.7, whole tree | **688 ms** | 3.20 s (4.6×) | 14.09 s (20.5×) | 2.03 s (3.0×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 9.5 MB | 36.3 MB | 30.9 MB | 20.3 MB |
| Linux 6.6 to 6.7, whole tree | 48.6 MB | 58.8 MB | 43.7 MB | 7.3 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,482 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
