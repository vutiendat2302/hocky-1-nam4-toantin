"""Bộ sinh thay thế, không phải mã gốc của đề. Dùng NumPy PCG64."""
import numpy as np

def baskets(n, seed=3565):
    """Mỗi giỏ có 8 mã rút có hoàn lại, sau đó bỏ trùng và có thể thêm một bộ."""
    rng = np.random.default_rng(seed)
    weights = np.arange(1, 501, dtype=float)**(-0.75)
    draws = rng.choice(500, (n, 8), p=weights/weights.sum())
    # Một kênh ngẫu nhiên độc lập để 10k là tiền tố của 100k.
    flags = np.random.default_rng(seed + 1).random(n) < 0.05
    return [set(row) | ({10, 11, 12} if add else set())
            for row, add in zip(draws.tolist(), flags)]

def vectors(seed=3565):
    rng = np.random.default_rng(seed)
    def unit(a):
        return a / np.linalg.norm(a, axis=1, keepdims=True)
    centers = unit(rng.normal(size=(20, 32)))
    def sample(n):
        return unit(np.repeat(centers, n, axis=0) + rng.normal(0, .08, (20*n, 32)))
    return sample(250), sample(2)

if __name__ == "__main__":
    import csv
    from pathlib import Path
    base = Path(__file__).resolve().parent
    for n in (10000, 100000):
        with (base/f"scale_{n}.csv").open("w", newline="") as f:
            out = csv.writer(f)
            out.writerow(["id", "items"])
            out.writerows((i, "|".join(map(str, sorted(s)))) for i,s in enumerate(baskets(n),1))
    X,Q = vectors()
    np.savez(base/"scale_vectors.npz", X=X, Q=Q)
