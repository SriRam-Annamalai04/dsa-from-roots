# dsa-from-roots

Data structures and algorithms, learned from the roots and built from scratch in Python.

Each topic gets its own folder with:
- a from-scratch implementation
- tests (pytest, plus property tests with hypothesis where it helps)
- a benchmark that checks the Big-O claim by doubling the input size
- a short note: the idea, the invariant, the complexity, and the input that breaks the naive approach
- three problems solved against the clock

This is a learning repo. Everything here is written to understand how things work, not to replace the standard library.

## Progress

| Week | Topic | Folder | Build | Tests | Benchmark matches claim | 3 problems unaided | Checks passed |
|---|---|---|---|---|---|---|---|
| 1 | Big-O, hashing | [01-hashing](01-hashing) | HashMap with resize | | | | |
| 2 | Two pointers, sliding window | 02-two-pointers-window | Window helper | | | | |
| 3 | Stacks, queues, linked lists | 03-lru-cache | LRU cache | | | | |
| 4 | Binary search | 04-binary-search | bisect from scratch | | | | |
| 5 | Recursion, trees, BST | 05-trees-bst | BST | | | | |
| 6 | Heaps, top-k | 06-heaps-topk | MinHeap, top-k search | | | | |
| 7 | Graphs | 07-graphs | Dependency resolver | | | | |
| 8 | Union-find, Dijkstra | 08-union-find-dijkstra | Grouping duplicate records | | | | |
| 9 | Dynamic programming, 1D | 09-dp-1d | Memo vs table | | | | |
| 10 | Dynamic programming, 2D | 10-dp-2d | Knapsack, edit distance | | | | |
| 11 | Backtracking, tries | 11-backtracking-tries | Trie autocomplete | | | | |
| 12 | Mixed timed practice | | | | | | |

## Run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                           # run every test
python 01-hashing/bench.py       # run one benchmark and save its plot
```

## Start a new topic

Copy `_template/` to a new folder (for example `02-two-pointers-window/`), rename the files, and fill in the README. Test files need unique names across the repo (for example `test_window.py`), because pytest imports them by file name.

## How a benchmark checks Big-O

`common/bench.py` runs the code at n, 2n, 4n and 8n and prints how much the time grows each time n doubles.

| Claim | Time when n doubles |
|---|---|
| O(1) | about the same |
| O(log n) | small constant added |
| O(n) | about 2x |
| O(n log n) | a bit over 2x |
| O(n^2) | about 4x |

When the measurement doesn't match the claim, the topic's README explains why.
