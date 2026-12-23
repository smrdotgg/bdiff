# macos-arm64

Apple M1 (Virtual), Darwin arm64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | **8.9 ms** | 10.2 ms (1.1×) | 89.0 ms (10.0×) | 18.5 ms (2.1×) | 16.4 ms (1.8×) |
| 90 MB, 10 lines changed | 10.3 ms | **9.9 ms** (1.0×) | 344 ms (33.4×) | 842 ms (81.7×) | 25.5 ms (2.5×) |
| 90 MB, 1% of lines changed | **16.2 ms** | 19.3 ms (1.2×) | 412 ms (25.4×) | 821 ms (50.6×) | 39.8 ms (2.5×) |
| 12 MB, every other line changed | **15.3 ms** | 18.4 ms (1.2×) | 81.4 ms (5.3×) | 177 ms (11.5×) | 30.3 ms (2.0×) |
| 18 MB, nothing in common | **17.9 ms** | **18.3 ms** (1.0×) | 130 ms (7.3×) | 306 ms (17.0×) | 27.0 ms (1.5×) |
| 12 MB, blocks in a new order | **14.2 ms** | 16.2 ms (1.1×) | 1.50 s (105.5×) | 528 ms (37.1×) | 1.29 s (90.7×) |
| 60,000 lines, 40 different ones | **16.5 ms** | **16.8 ms** (1.0×) | 912 ms (55.3×) | 179 ms (10.9×) | 844 ms (51.2×) |

## Memory

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| 90 MB, equal | 2.8 MB | 1.3 MB | 171.9 MB | 1.8 MB | 1.3 MB |
| 90 MB, 10 lines changed | 4.0 MB | 1.6 MB | 271.2 MB | 217.8 MB | 21.0 MB |
| 90 MB, 1% of lines changed | 10.6 MB | 3.0 MB | 291.9 MB | 223.4 MB | 27.8 MB |
| 12 MB, every other line changed | 21.0 MB | 11.3 MB | 41.3 MB | 36.0 MB | 17.4 MB |
| 18 MB, nothing in common | 22.2 MB | 12.9 MB | 66.7 MB | 61.7 MB | 16.9 MB |
| 12 MB, blocks in a new order | 28.0 MB | 13.3 MB | 40.0 MB | 31.3 MB | 23.2 MB |
| 60,000 lines, 40 different ones | 18.8 MB | 17.6 MB | 8.4 MB | 7.7 MB | 5.1 MB |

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

Apple M1 (Virtual), Darwin arm64. Fastest of up to 15 runs.

- bdiff: bdiff 0.3.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | **14.3 ms** | 19.9 ms (1.4×) | 133 ms (9.3×) | 142 ms (9.9×) | 26.2 ms (1.8×) |

## Memory

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 8.2 MB | 6.5 MB | 37.4 MB | 28.2 MB | 22.1 MB |

## Changed lines

| | bdiff | bdiff on one core | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|--:|
| SQLite 3.44 to 3.50, one 9 MB file | 30,482 | 30,482 | 30,574 | 30,544 | 30,636 |
