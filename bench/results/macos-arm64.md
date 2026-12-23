# macos-arm64

Apple M1 (Virtual), Darwin arm64. Fastest of up to 11 runs.

- bdiff: bdiff 0.1.0
- GNU diff: diff (GNU diffutils) 3.10
- git diff: git version 2.56.1
- Blood's bdiff: bdiff 0.2.3

## Time

| | bdiff | GNU diff | git diff | Blood's bdiff |
|:--|--:|--:|--:|--:|
| 90 MB, equal | **26.7 ms** | 270 ms (10.1×) | 549 ms (20.6×) | 32.9 ms (1.2×) |
| 90 MB, 10 lines changed | **21.8 ms** | 464 ms (21.3×) | 2.49 s (114.2×) | 32.6 ms (1.5×) |
| 90 MB, 1% of lines changed | **38.7 ms** | 601 ms (15.5×) | 1.90 s (49.2×) | 50.0 ms (1.3×) |
| 12 MB, every other line changed | 40.6 ms | 100 ms (2.5×) | 327 ms (8.0×) | **38.9 ms** (1.0×) |
| 18 MB, nothing in common | 38.6 ms | 114 ms (3.0×) | 427 ms (11.1×) | **28.3 ms** (0.7×) |
| 12 MB, blocks in a new order | **30.3 ms** | 1.60 s (52.9×) | 696 ms (22.9×) | 1.41 s (46.4×) |
| 60,000 lines, 40 different ones | **24.6 ms** | 1.24 s (50.6×) | 187 ms (7.6×) | 1.00 s (40.8×) |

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
