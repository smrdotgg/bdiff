# macos-arm64

Apple M1 (Virtual), Darwin arm64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **9.7 ms** | 80.1 ms (8.3×) | 415 ms (42.9×) | 17.6 ms (1.8×) |
| 90 MB, 10 lines changed | **11.8 ms** | 401 ms (33.9×) | 1.83 s (154.7×) | 29.9 ms (2.5×) |
| 90 MB, 1% of lines changed | **21.9 ms** | 482 ms (22.0×) | 1.78 s (81.0×) | 45.0 ms (2.1×) |
| 12 MB, every other line changed | **22.1 ms** | 114 ms (5.1×) | 358 ms (16.2×) | 38.7 ms (1.8×) |
| 18 MB, nothing in common | **20.5 ms** | 158 ms (7.7×) | 482 ms (23.5×) | 30.2 ms (1.5×) |
| 12 MB, blocks in a new order | **15.9 ms** | 1.65 s (103.7×) | 686 ms (43.2×) | 1.48 s (93.2×) |
| 60,000 lines, 40 different ones | **26.0 ms** | 1.01 s (38.9×) | 191 ms (7.4×) | 875 ms (33.7×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | 3.3 MB | 171.8 MB | 1.9 MB | 1.2 MB |
| 90 MB, 10 lines changed | 4.0 MB | 271.2 MB | 218.0 MB | 21.0 MB |
| 90 MB, 1% of lines changed | 9.3 MB | 291.9 MB | 224.0 MB | 28.0 MB |
| 12 MB, every other line changed | 21.2 MB | 41.2 MB | 36.0 MB | 16.9 MB |
| 18 MB, nothing in common | 22.0 MB | 66.7 MB | 61.8 MB | 16.8 MB |
| 12 MB, blocks in a new order | 28.2 MB | 40.0 MB | 31.3 MB | 23.2 MB |
| 60,000 lines, 40 different ones | 18.9 MB | 6.7 MB | 6.7 MB | 4.6 MB |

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

Apple M1 (Virtual), Darwin arm64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **12.0 ms** | 83.9 ms (7.0×) | 177 ms (14.7×) | 21.8 ms (1.8×) |

## Memory

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 7.4 MB | 37.5 MB | 28.4 MB | 21.8 MB |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,482 | 30,574 | 30,544 | 30,636 |
