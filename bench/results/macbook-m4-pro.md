# macbook-m4-pro

Apple M4 Pro, Darwin arm64. Fastest of up to 41 runs.

- bdiff: bdiff 0.1.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.54.0 (Apple Git-157)
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **10.8 ms** | 46.8 ms (4.4×) | 148 ms (13.7×) | 11.9 ms (1.1×) |
| 90 MB, 10 lines changed | **10.9 ms** | 200 ms (18.3×) | 802 ms (73.4×) | 16.6 ms (1.5×) |
| 90 MB, 1% of lines changed | **20.6 ms** | 259 ms (12.6×) | 794 ms (38.5×) | 24.7 ms (1.2×) |
| 12 MB, every other line changed | 21.5 ms | 45.7 ms (2.1×) | 143 ms (6.6×) | **20.1 ms** (0.9×) |
| 18 MB, nothing in common | 20.5 ms | 64.3 ms (3.1×) | 226 ms (11.0×) | **16.7 ms** (0.8×) |
| 12 MB, blocks in a new order | **14.9 ms** | 857 ms (57.7×) | 400 ms (26.9×) | 744 ms (50.1×) |
| 60,000 lines, 40 different ones | **14.8 ms** | 591 ms (39.9×) | 118 ms (8.0×) | 503 ms (34.0×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 1.3 MB | 172.0 MB | 1.9 MB | 1.4 MB |
| 90 MB, 10 lines changed | 1.5 MB | 328.4 MB | 219.1 MB | 21.0 MB |
| 90 MB, 1% of lines changed | 3.1 MB | 355.2 MB | 224.3 MB | 27.6 MB |
| 12 MB, every other line changed | 17.4 MB | 51.7 MB | 38.3 MB | 18.8 MB |
| 18 MB, nothing in common | 11.7 MB | 77.5 MB | 61.7 MB | 17.1 MB |
| 12 MB, blocks in a new order | 7.4 MB | 49.7 MB | 32.9 MB | 21.5 MB |
| 60,000 lines, 40 different ones | 18.0 MB | 7.1 MB | 6.8 MB | 5.9 MB |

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

Apple M4 Pro, Darwin arm64. Fastest of up to 41 runs.

- bdiff: bdiff 0.1.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.54.0 (Apple Git-157)
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **14.6 ms** | 51.5 ms (3.5×) | 90.7 ms (6.2×) | 15.1 ms (1.0×) |
| Linux 6.6 to 6.7, whole tree | **3.63 s** | 5.52 s (1.5×) | 15.03 s (4.1×) | 4.61 s (1.3×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 10.3 MB | 44.3 MB | 33.2 MB | 23.5 MB |
| Linux 6.6 to 6.7, whole tree | 39.7 MB | 173.1 MB | 62.7 MB | 14.3 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,486 | 30,574 | 30,544 | 30,636 |
| Linux 6.6 to 6.7, whole tree | 1,279,418 | 1,280,418 | 1,247,425 | 1,281,528 |
