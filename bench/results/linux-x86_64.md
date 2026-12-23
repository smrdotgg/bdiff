# linux-x86_64

AMD EPYC 9V74 80-Core Processor, Linux x86_64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **17.0 ms** | 142 ms (8.4×) | 161 ms (9.5×) | **17.0 ms** (1.0×) |
| 90 MB, 10 lines changed | **22.0 ms** | 546 ms (24.8×) | 1.31 s (59.4×) | 39.0 ms (1.8×) |
| 90 MB, 1% of lines changed | **38.0 ms** | 691 ms (18.2×) | 1.37 s (36.0×) | 62.7 ms (1.7×) |
| 12 MB, every other line changed | 45.7 ms | 84.3 ms (1.8×) | 186 ms (4.1×) | **43.7 ms** (1.0×) |
| 18 MB, nothing in common | 51.0 ms | 155 ms (3.0×) | 337 ms (6.6×) | **47.8 ms** (0.9×) |
| 12 MB, blocks in a new order | **31.9 ms** | 1.80 s (56.5×) | 711 ms (22.3×) | 1.29 s (40.3×) |
| 60,000 lines, 40 different ones | **27.4 ms** | 1.07 s (39.1×) | 218 ms (8.0×) | 803 ms (29.3×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 0.1 MB | 170.8 MB | 0.3 MB | 0.3 MB |
| 90 MB, 10 lines changed | 0.1 MB | 267.7 MB | 214.3 MB | 19.5 MB |
| 90 MB, 1% of lines changed | 1.5 MB | 290.6 MB | 221.6 MB | 25.7 MB |
| 12 MB, every other line changed | 17.7 MB | 40.2 MB | 34.1 MB | 16.0 MB |
| 18 MB, nothing in common | 11.7 MB | 65.7 MB | 59.8 MB | 15.7 MB |
| 12 MB, blocks in a new order | 5.0 MB | 40.1 MB | 29.1 MB | 20.8 MB |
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

AMD EPYC 9V45 96-Core Processor, Linux x86_64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **21.2 ms** | 91.1 ms (4.3×) | 118 ms (5.6×) | 28.2 ms (1.3×) |
| Linux 6.6 to 6.7, whole tree | **604 ms** | 2.61 s (4.3×) | 11.19 s (18.5×) | 1.75 s (2.9×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 8.1 MB | 36.3 MB | 30.9 MB | 20.3 MB |
| Linux 6.6 to 6.7, whole tree | 24.6 MB | 58.8 MB | 43.7 MB | 7.3 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,486 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
