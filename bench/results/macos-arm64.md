# macos-arm64

Apple M1 (Virtual), Darwin arm64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **22.0 ms** | 191 ms (8.7×) | 483 ms (21.9×) | **21.9 ms** (1.0×) |
| 90 MB, 10 lines changed | **21.2 ms** | 501 ms (23.7×) | 2.11 s (99.8×) | 31.2 ms (1.5×) |
| 90 MB, 1% of lines changed | **36.2 ms** | 587 ms (16.2×) | 2.02 s (55.8×) | 47.5 ms (1.3×) |
| 12 MB, every other line changed | **43.1 ms** | 96.4 ms (2.2×) | 320 ms (7.4×) | **42.7 ms** (1.0×) |
| 18 MB, nothing in common | 58.5 ms | 166 ms (2.8×) | 527 ms (9.0×) | **36.6 ms** (0.6×) |
| 12 MB, blocks in a new order | **32.6 ms** | 2.00 s (61.3×) | 788 ms (24.2×) | 1.73 s (53.1×) |
| 60,000 lines, 40 different ones | **26.5 ms** | 1.18 s (44.5×) | 211 ms (8.0×) | 982 ms (37.0×) |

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

Apple M1 (Virtual), Darwin arm64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.1
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 29.1 ms | 110 ms (3.8×) | 222 ms (7.6×) | **28.3 ms** (1.0×) |

## Changed lines

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,486 | 30,574 | 30,544 | 30,636 |
