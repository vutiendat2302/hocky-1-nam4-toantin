"""Sinh dữ liệu giỏ hàng bằng NumPy PCG64."""
import csv
from pathlib import Path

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


def generate(n):
    path = Path(__file__).with_name(f"scale_{n}.csv")
    with path.open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["id", "items"])
        for i, basket in enumerate(baskets(n), 1):
            writer.writerow([i, "|".join(map(str, sorted(basket)))])


if __name__ == "__main__":
    generate(10_000)
    generate(100_000)
