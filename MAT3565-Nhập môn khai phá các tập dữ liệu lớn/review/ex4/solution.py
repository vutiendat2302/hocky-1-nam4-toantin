import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"

import csv
from math import acos, pi
from pathlib import Path
from statistics import median
from time import perf_counter
import numpy as np
from generate_scale_data import generate

HERE = Path(__file__).resolve().parent


def read_vectors(file):
    with (HERE / file).open() as f:
        rows = list(csv.reader(f))[1:]
    return [row[0] for row in rows], np.array([row[1:] for row in rows], dtype=int)


def bits(x, H):
    return (x @ H.T >= 0).astype(np.uint8)


def build(X, planes, b, r):
    index = [{} for _ in range(b)]
    for i, signature in enumerate(bits(X, planes)):
        for band, key in enumerate(signature.reshape(b, r)):
            index[band].setdefault(key.tobytes(), []).append(i)
    return index


def lookup(q, planes, index):
    ids = set()
    for table, key in zip(index, bits(q, planes).reshape(len(index), -1)):
        ids.update(table.get(key.tobytes(), []))
    return sorted(ids)


def small():
    names, vectors = read_vectors("hw04_vectors.csv")
    _, H = read_vectors("hw04_hyperplanes.csv")
    q, X = vectors[0], vectors[1:]
    ids = names[1:]
    scores = X @ q / (np.linalg.norm(X, axis=1) * np.linalg.norm(q))
    order = sorted(range(len(X)), key=lambda i: (-scores[i], ids[i]))
    truth = {i for i in order if scores[i] >= 0.80}
    print("1. Cosine", dict(zip(ids, scores.tolist())))
    print("Top 3", [ids[i] for i in order[:3]], "Đạt", sorted(ids[i] for i in truth))
    print("2. Tích vô hướng và chữ ký")
    for name, x in zip(names, vectors):
        print(name, x @ H.T, bits(x, H))
    found = lookup(q, H, build(X, H, 3, 2))
    print("Xếp lại", [ids[i] for i in order if i in found])
    print("Sai", [ids[i] for i in set(found) - truth], "Sót", [ids[i] for i in truth - set(found)])
    print("Recall", len(truth.intersection(found)) / len(truth), "Giảm", 1-len(found)/len(X))
    print("3. Xác suất trùng một bit và khớp ít nhất một dải")
    for c in (0, 0.5, 0.9):
        p = 1 - acos(c) / pi
        print(c, p, 1 - (1 - p**2)**3)


def timed(fn):
    fn()  # làm nóng
    times = []
    for _ in range(5):
        start = perf_counter()
        result = fn()
        times.append(1000 * (perf_counter() - start))
    return result, median(times)


def experiment():
    path = HERE / "scale_vectors.npz"
    if not path.exists():
        generate()
    with np.load(path) as data:
        X, Q = data["X"], data["Q"]
    H = np.random.default_rng(42).normal(size=(64, 32))
    truth, elapsed = timed(lambda: [np.flatnonzero(X @ q >= 0.8) for q in Q])
    total = sum(map(len, truth))
    print("4. Vét cạn và LSH")
    rows = [["exact", total, 1, len(X), len(X)*len(Q), 0, elapsed, 0, 0]]
    for b, r in [(8, 4), (16, 4), (8, 8)]:
        planes = H[:b*r]
        index, build_ms = timed(lambda: build(X, planes, b, r))

        def query_all():
            matches, count = [], 0
            for q in Q:
                ids = np.array(lookup(q, planes, index), dtype=int)
                count += len(ids)
                matches.append(ids[X[ids] @ q >= 0.8])
            return matches, count

        (matches, count), query_ms = timed(query_all)
        assert all(set(hit) <= set(ref) for hit, ref in zip(matches, truth))
        hits = sum(map(len, matches))
        rows.append([f"{b}x{r}", hits, hits/total if total else 0, count/len(Q),
                     count, build_ms, query_ms, len(X)*b*r//8, len(X)*b*4])
    with (HERE / "experiment.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow("method hits recall mean_candidates cosines build_ms query_ms signature_bytes id_bytes".split())
        for row in rows:
            print(*row)
            out.writerow(row)


if __name__ == "__main__":
    small()
    experiment()
