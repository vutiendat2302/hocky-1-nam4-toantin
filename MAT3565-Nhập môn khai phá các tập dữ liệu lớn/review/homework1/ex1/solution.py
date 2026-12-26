import csv
import gc
import tracemalloc
from collections import Counter
from itertools import combinations
from math import ceil
from pathlib import Path
from time import perf_counter

from generate_scale_data import generate


def apriori(data, support, max_size=None):
    threshold = ceil(support * len(data))
    counts = Counter((item,) for basket in data for item in basket)
    frequent, stats = {}, []
    k, joined = 1, len(counts)

    while counts:
        level = {x: n for x, n in counts.items() if n >= threshold}
        stats.append((k, joined, len(counts), len(level)))
        frequent.update(level)
        if not level or k == max_size:
            break
        if k == 1:
            items = {x[0] for x in level}

        # Ghép hai tập cùng tiền tố, rồi kiểm tra các tập con kích thước k.
        counts, joined = {}, 0
        for a, b in combinations(sorted(level), 2):
            if a[:-1] == b[:-1]:
                x = a + (b[-1],)
                joined += 1
                if all(part in level for part in combinations(x, k)):
                    counts[x] = 0

        k += 1
        if not counts:
            break
        for basket in data:
            for x in combinations(sorted(basket & items), k):
                if x in counts:
                    counts[x] += 1
    return frequent, stats


def rules(freq, total):
    for group, n in sorted(freq.items(), key=lambda pair: (len(pair[0]), pair[0])):
        if len(group) < 2:
            continue
        for y in reversed(group):
            left = tuple(x for x in group if x != y)
            confidence = n / freq[left]
            lift = confidence / (freq[(y,)] / total)
            yield left, y, n / total, confidence, lift


def itemset(items):
    return "{" + ", ".join(items) + "}"


def check_small():
    with Path(__file__).with_name("hw01_transactions.csv").open() as f:
        data = [set(row["items"].split("|")) for row in csv.DictReader(f)]
    freq, stats = apriori(data, 0.40)

    # Vét cạn độc lập trên cả 6 mặt hàng.
    items = sorted(set.union(*data))
    exact = {}
    for k in range(1, len(items) + 1):
        for group in combinations(items, k):
            n = sum(set(group) <= basket for basket in data)
            if n >= 4:
                exact[group] = n
    assert freq == exact
    print("Trùng khớp với vét cạn:", len(freq), "tập phổ biến")
    print("k, sau ghép, sau tỉa, phổ biến:", stats)
    for group, n in sorted(freq.items(), key=lambda pair: (len(pair[0]), pair[0])):
        print(itemset(group), "=", n)
    print("STT | Luật | support | confidence | lift | Kết quả")
    candidates = list(rules(freq, len(data)))
    passed = 0
    for i, (left, y, s, c, lift) in enumerate(candidates, 1):
        ok = s >= 0.40 and c >= 0.70
        passed += ok
        print(f"{i} | {itemset(left)} -> {itemset([y])} | {s:.4f} | "
              f"{c:.4f} | {lift:.4f} | {'Đạt' if ok else 'Loại'}")
    print(f"{len(candidates)} luật, {passed} đạt, {len(candidates) - passed} bị loại")


def benchmark(n):
    path = Path(__file__).with_name(f"scale_{n}.csv")
    if not path.exists():
        generate(n)
    with path.open() as f:
        data = [set(map(int, row["items"].split("|"))) for row in csv.DictReader(f)]
    start = perf_counter()
    _, stats = apriori(data, 0.02, 3)
    elapsed = perf_counter() - start

    # Đo riêng để tracemalloc không làm sai lệch thời gian.
    gc.collect()
    tracemalloc.start()
    apriori(data, 0.02, 3)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    print(f"\n{n} giỏ | {elapsed:.4f} s | {peak / 2**20:.4f} MiB")
    print("k, sau ghép, sau tỉa, phổ biến:", stats)


if __name__ == "__main__":
    check_small()
    benchmark(10_000)
    benchmark(100_000)
