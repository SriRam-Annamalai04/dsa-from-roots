# Big-O and hashing

Week 1 · 20 to 26 Dec 2026 · Status: not started

Topics: time and space complexity, Big-O, amortised cost; cost of Python list and dict operations; hash functions, collisions (chaining, open addressing), load factor, resizing.

Build: `hashmap.py` (separate chaining with automatic resize). Tests in `test_hashmap.py`: the acceptance tests are already there and switch on once your HashMap works; add your own below them.

Expected output: same results as `dict` on 10,000 random operations; average `get` time roughly flat from n = 1,000 to 1,000,000; load factor never above 0.75.

## The idea in one paragraph (no jargon)

## The invariant (what stays true at every step)

## Complexity: time and space, and why

| Operation | Average | Worst case | Why |
|---|---|---|---|
| put | | | |
| get | | | |
| delete | | | |
| resize | | | |

## Benchmark: what the plot shows

![benchmark](bench.png)

Claim: O(1) average for get. Measured: <fill in>. Matches? <yes / no, and why>

## Where it breaks

What input makes every key land in the same bucket, and what happens to get then?

## Problems solved

| Problem | Date | Time taken | Unaided? | Re-solved after 3 days? |
|---|---|---|---|---|
| | | | | |

## Checks (all five before the week counts as done)

- [ ] Solved 2 unseen medium problems in 30 minutes each, no hints
- [ ] Explained the invariant aloud
- [ ] Built the structure from scratch
- [ ] Named the input that breaks the naive approach
- [ ] Re-solved a missed problem 3 days later
