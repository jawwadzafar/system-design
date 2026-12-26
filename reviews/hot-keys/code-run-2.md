# Code and sum run: hot-keys, revision 2, 26 December 2026

The page's Python, extracted from the page; 32 threads, thread switch interval 1 microsecond, ids shuffled and retried. Stock check: a separate model of self-check 3 (10 parts of 10, 150 buyers, 4 tries each, id checked under the whole key). Three runs gave the same output:

```
max line 41
N=10, each id 3x, 32 threads: 10000
raised to 20, all retried again: 10000
10000 new at N=20: 20000
lowered to 10: 14908
stock: sold 100 left 0
collision 0.5814 units 10000 20000 cache 2000 20 copies 3
```

Lowering N gives a low total, as expected: the page says not to while dropped parts hold counts.
