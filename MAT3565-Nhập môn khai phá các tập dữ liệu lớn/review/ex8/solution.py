import csv
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def read_graph():
    with (HERE / "hw08_nodes.csv").open() as f:
        nodes = [row["id"] for row in csv.DictReader(f)]
    index = {name: i for i, name in enumerate(nodes)}
    adj = [[] for _ in nodes]
    with (HERE / "hw08_edges.csv").open() as f:
        for row in csv.DictReader(f):
            adj[index[row["src"]]].append(index[row["dst"]])
    return nodes, adj


def step(adj, x, alpha, v):
    lost = sum(x[j] for j, dst in enumerate(adj) if not dst)
    y = (1 - alpha + alpha*lost) * v
    for j, dst in enumerate(adj):
        if dst:
            w = alpha*x[j] / len(dst)
            for i in dst:
                y[i] += w
    return y


def solve(adj, alpha, v):
    x = np.full(len(adj), 1/len(adj))
    for t in range(1, 10001):
        y = step(adj, x, alpha, v)
        assert y.min() >= 0 and abs(y.sum() - 1) < 1e-12
        delta = abs(y - x).sum()
        x = y
        if delta < 1e-8:
            residual = abs(step(adj, x, alpha, v) - x).sum()
            return x, t, delta, residual
    raise RuntimeError("Chưa hội tụ sau 10.000 vòng")


def main():
    nodes, adj = read_graph()
    v = np.full(len(nodes), 1/len(nodes))
    print("1. Cạnh ra", dict(zip(nodes, [[nodes[i] for i in dst] for dst in adj])))
    print("Cột treo dùng v =", v)
    print("2. Ba vòng đầu, khối lượng mất nếu bỏ F ở bước đầu:", 0.85*v[nodes.index("F")])
    x = v.copy()
    for t in range(1, 4):
        x = step(adj, x, 0.85, v)
        print(t, x, "Tổng", x.sum())

    def report(alpha, teleport):
        scores, steps, diff, residual = solve(adj, alpha, teleport)
        rank = dict(zip(nodes, scores))
        order = sorted(nodes, key=lambda name: (-rank[name], name))
        print(alpha, scores, order, "Tổng", scores.sum())
        print("Số vòng", steps, "Sai khác", diff, "Phần dư", residual)

    print("3. PageRank đều")
    for alpha in (0.50, 0.85, 0.95):
        report(alpha, v)
    print("4. PageRank cá nhân hóa")
    personal = np.array([0.5 if name in ("A", "D") else 0.0 for name in nodes])
    report(0.85, personal)


if __name__ == "__main__":
    np.set_printoptions(precision=9)
    main()
