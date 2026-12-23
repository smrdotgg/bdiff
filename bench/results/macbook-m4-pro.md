# macbook-m4-pro

Apple M4 Pro, Darwin arm64. Fastest of up to 20 runs.

- bdiff: bdiff 0.3.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.54.0 (Apple Git-157)
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | **3.7 ms** | 5.9 ms (1.6×) | 45.4 ms (12.3×) | 14.7 ms (4.0×) | 11.5 ms (3.1×) |
| 90 MB, 10 lines changed | **4.9 ms** | 6.4 ms (1.3×) | 190 ms (38.5×) | 465 ms (94.5×) | 15.7 ms (3.2×) |
| 90 MB, 1% of lines changed | **8.9 ms** | 12.4 ms (1.4×) | 246 ms (27.6×) | 497 ms (55.8×) | 23.5 ms (2.6×) |
| 12 MB, every other line changed | **8.0 ms** | 11.2 ms (1.4×) | 51.4 ms (6.4×) | 109 ms (13.6×) | 19.3 ms (2.4×) |
| 18 MB, nothing in common | **8.9 ms** | 11.4 ms (1.3×) | 76.5 ms (8.6×) | 178 ms (20.0×) | 15.6 ms (1.8×) |
| 12 MB, blocks in a new order | **8.6 ms** | 10.1 ms (1.2×) | 850 ms (99.0×) | 364 ms (42.4×) | 731 ms (85.1×) |
| 60,000 lines, 40 different ones | **10.9 ms** | **10.9 ms** (1.0×) | 574 ms (52.6×) | 119 ms (10.9×) | 485 ms (44.4×) |

## Memory

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | 7.8 MB | 1.5 MB | 172.0 MB | 1.8 MB | 1.4 MB |
| 90 MB, 10 lines changed | 8.5 MB | 1.6 MB | 328.4 MB | 219.0 MB | 21.0 MB |
| 90 MB, 1% of lines changed | 24.2 MB | 3.3 MB | 355.2 MB | 224.2 MB | 27.6 MB |
| 12 MB, every other line changed | 36.1 MB | 12.3 MB | 51.7 MB | 38.1 MB | 18.8 MB |
| 18 MB, nothing in common | 34.8 MB | 10.1 MB | 77.5 MB | 61.6 MB | 17.1 MB |
| 12 MB, blocks in a new order | 38.5 MB | 14.1 MB | 49.7 MB | 32.8 MB | 21.4 MB |
| 60,000 lines, 40 different ones | 19.9 MB | 16.4 MB | 7.1 MB | 6.7 MB | 6.0 MB |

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

Apple M4 Pro, Darwin arm64. Fastest of up to 10 runs.

- bdiff: bdiff 0.3.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.54.0 (Apple Git-157)
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **4.8 ms** | 10.3 ms (2.1×) | 51.0 ms (10.6×) | 61.9 ms (12.8×) | 14.3 ms (3.0×) |
| Linux 6.6 to 6.7, whole tree | **1.33 s** | 3.18 s (2.4×) | 4.20 s (3.2×) | 5.88 s (4.4×) | 3.35 s (2.5×) |

## Memory

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 15.8 MB | 5.8 MB | 44.3 MB | 33.0 MB | 23.5 MB |
| Linux 6.6 to 6.7, whole tree | 47.7 MB | 26.9 MB | 168.8 MB | 54.5 MB | 14.0 MB |

## Changed lines

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,482 | 30,482 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
