"""Sinh dữ liệu vector và truy vấn cho Ex4 trong scale_vectors.npz."""
from pathlib import Path
import numpy as np


def generate():
    rng = np.random.default_rng(3565)

    def normalize(x):
        return x / np.linalg.norm(x, axis=1, keepdims=True)

    centers = normalize(rng.normal(size=(20, 32)))

    def sample(per_cluster):
        points = np.repeat(centers, per_cluster, axis=0)
        return normalize(points + rng.normal(0, 0.08, points.shape))

    path = Path(__file__).with_name("scale_vectors.npz")
    np.savez(path, X=sample(250), Q=sample(2))


if __name__ == "__main__":
    generate()
