#!/usr/bin/env python3
"""Counting sort — O(n+k) non-comparison integer sort."""
import sys, random, time
def counting_sort(arr):
    if not arr: return arr
    lo, hi = min(arr), max(arr)
    count = [0] * (hi - lo + 1)
    for x in arr: count[x - lo] += 1
    result = []
    for i, c in enumerate(count): result.extend([i + lo] * c)
    return result
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    arr = [random.randint(0, 100) for _ in range(n)]
    print(f"Input:  {arr[:20]}")
    t = time.time(); result = counting_sort(arr); t = time.time()-t
    print(f"Sorted: {result[:20]}")
    print(f"N={n}, range=[{min(arr)},{max(arr)}], time={t:.6f}s")
