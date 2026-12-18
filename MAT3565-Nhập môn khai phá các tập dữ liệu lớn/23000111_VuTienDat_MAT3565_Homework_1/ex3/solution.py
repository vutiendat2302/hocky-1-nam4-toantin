import csv
from itertools import combinations
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def read_items(name):
    with (HERE / name).open() as f:
        return [row["items"].split("|") for row in csv.DictReader(f)]


def minhash(sets, orders):
    rows = []
    for order in orders:
        rank = {x: i for i, x in enumerate(order, 1)}
        rows.append([min(rank[x] for x in s) for s in sets])
    return np.array(rows, dtype=np.uint32)


def candidates(signature, rows):
    result = set()
    for start in range(0, len(signature), rows):
        band = signature[start:start + rows]
        buckets = {}
        for i, column in enumerate(band.T):
            buckets.setdefault(tuple(column), []).append(i)
        result.update(pair for ids in buckets.values() for pair in combinations(ids, 2))
        print("Dải", start // rows + 1, band.T.tolist())
    return result


def estimate(signature):
    return np.mean(signature[:, :, None] == signature[:, None, :], axis=0)


def show(pairs):
    return [(f"S{i+1}", f"S{j+1}") for i, j in sorted(pairs)]


def main():
    sets = [set(x) for x in read_items("hw03_sets.csv")]
    pairs = list(combinations(range(len(sets)), 2))
    exact = np.array([[len(a & b) / len(a | b) for b in sets] for a in sets])
    truth = {p for p in pairs if exact[p] >= 0.60}
    np.set_printoptions(precision=6)
    print("1. Jaccard\n", exact, "\nCặp đúng", show(truth))

    signature = minhash(sets, read_items("hw03_permutations.csv"))
    approx = estimate(signature)
    error = abs(approx - exact)
    print("2. Chữ ký\n", signature, "\nƯớc lượng\n", approx)
    for p in pairs:
        print(show([p])[0], f"{exact[p]:.6f} {approx[p]:.6f} {error[p]:.6f}")
    print("Sai số lớn nhất", show([max(pairs, key=lambda p: error[p])]), error.max())

    print("3. Banding")
    found = candidates(signature, 2)
    hits = found & truth
    print("Ứng viên", show(found), "Sau lọc", show(hits))
    print("Sai", show(found - truth), "Bỏ sót", show(truth - found))
    print("Precision", len(hits) / len(found) if found else 0)
    print("Recall", len(hits) / len(truth) if truth else 0)

    print("4. Xác suất với (3,2) và (2,3)")
    for s in (0.2, 0.6, 0.8):
        print(s, 1 - (1 - s**2)**3, 1 - (1 - s**3)**2)

    print("5. MAE theo seed và trung bình")
    universe = sorted(set.union(*sets))
    with (HERE / "mae.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["length", "seed0", "seed1", "seed2", "seed3", "seed4", "mean"])
        for m in (24, 96, 384):
            errors = []
            for seed in range(5):
                rng = np.random.default_rng(seed)
                orders = (rng.permutation(universe) for _ in range(m))
                diff = abs(estimate(minhash(sets, orders)) - exact)
                errors.append(np.mean([diff[p] for p in pairs]))
            row = [m] + [f"{e:.9f}" for e in errors + [np.mean(errors)]]
            print(*row)
            out.writerow(row)


if __name__ == "__main__":
    main()
