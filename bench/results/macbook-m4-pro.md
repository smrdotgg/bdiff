# macbook-m4-pro

Apple M4 Pro, Darwin arm64. Fastest of up to 20 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.54.0 (Apple Git-157)
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **3.8 ms** | 47.8 ms (12.4×) | 158 ms (41.2×) | 12.5 ms (3.3×) |
| 90 MB, 10 lines changed | **5.6 ms** | 204 ms (36.2×) | 789 ms (140.2×) | 16.8 ms (3.0×) |
| 90 MB, 1% of lines changed | **9.8 ms** | 260 ms (26.7×) | 829 ms (84.8×) | 24.6 ms (2.5×) |
| 12 MB, every other line changed | **8.7 ms** | 52.1 ms (6.0×) | 152 ms (17.4×) | 19.9 ms (2.3×) |
| 18 MB, nothing in common | **9.2 ms** | 78.5 ms (8.5×) | 237 ms (25.8×) | 16.0 ms (1.7×) |
| 12 MB, blocks in a new order | **9.5 ms** | 857 ms (89.8×) | 405 ms (42.5×) | 733 ms (76.9×) |
| 60,000 lines, 40 different ones | **14.1 ms** | 578 ms (41.0×) | 120 ms (8.5×) | 493 ms (34.9×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 6.6 MB | 172.0 MB | 1.8 MB | 1.4 MB |
| 90 MB, 10 lines changed | 9.9 MB | 328.4 MB | 219.1 MB | 21.0 MB |
| 90 MB, 1% of lines changed | 19.2 MB | 355.2 MB | 224.3 MB | 27.6 MB |
| 12 MB, every other line changed | 40.1 MB | 51.7 MB | 38.2 MB | 18.8 MB |
| 18 MB, nothing in common | 40.1 MB | 77.5 MB | 61.7 MB | 17.1 MB |
| 12 MB, blocks in a new order | 40.7 MB | 49.7 MB | 32.9 MB | 21.4 MB |
| 60,000 lines, 40 different ones | 18.5 MB | 7.1 MB | 6.7 MB | 5.9 MB |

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

Apple M4 Pro, Darwin arm64. Fastest of up to 10 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.54.0 (Apple Git-157)
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **5.6 ms** | 52.0 ms (9.4×) | 93.2 ms (16.8×) | 14.6 ms (2.6×) |
| Linux 6.6 to 6.7, whole tree | **1.38 s** | 4.31 s (3.1×) | 13.15 s (9.5×) | 3.48 s (2.5×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 18.9 MB | 44.3 MB | 33.1 MB | 23.5 MB |
| Linux 6.6 to 6.7, whole tree | 53.8 MB | 172.4 MB | 55.5 MB | 14.0 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,482 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
