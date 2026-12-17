"""Week 1: a hash map built from scratch (separate chaining + resize).

Build every method yourself. Do not wrap Python's dict inside it; the point is
to see how buckets, collisions and resizing actually work.

Suggested design (change it if you have a better one, and say why in the README):
- `self._buckets`: a list of buckets; each bucket is a list of (key, value) pairs
- index of a key = hash(key) % number_of_buckets
- after a put, if load factor > MAX_LOAD_FACTOR, double the bucket count and
  re-insert every pair (rehash)
"""

from __future__ import annotations

from typing import Any, Iterator

MAX_LOAD_FACTOR = 0.75
INITIAL_CAPACITY = 8


class HashMap:
    def __init__(self, capacity: int = INITIAL_CAPACITY) -> None:
        raise NotImplementedError

    def put(self, key: Any, value: Any) -> None:
        """Insert or overwrite. Resize when the load factor goes above MAX_LOAD_FACTOR."""
        raise NotImplementedError

    def get(self, key: Any, default: Any = None) -> Any:
        """Return the value for key, or default if the key is missing."""
        raise NotImplementedError

    def delete(self, key: Any) -> None:
        """Remove key. Raise KeyError if it is missing (same as `del d[key]`)."""
        raise NotImplementedError

    def __contains__(self, key: Any) -> bool:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def __iter__(self) -> Iterator[Any]:
        """Iterate over keys."""
        raise NotImplementedError

    @property
    def capacity(self) -> int:
        """Current number of buckets."""
        raise NotImplementedError

    @property
    def load_factor(self) -> float:
        """Number of keys divided by number of buckets."""
        raise NotImplementedError
