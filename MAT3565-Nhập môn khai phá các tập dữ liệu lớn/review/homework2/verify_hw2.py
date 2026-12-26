"""Kiểm chứng độc lập toàn bộ phép tính và mô phỏng cho MAT3565 Homework 2."""
from collections import Counter
from fractions import Fraction
import heapq
from itertools import combinations
import math
import random


def verify_q1():
    """Bài 1: Bước đi ngẫu nhiên 2 bước từ B và phân phối ngữ cảnh."""
    adj = {
        "A": ["B", "C"],
        "B": ["A", "C"],
        "C": ["A", "B", "D"],
        "D": ["C", "E", "F"],
        "E": ["D", "F"],
        "F": ["D", "E"],
    }
    nodes = ["A", "B", "C", "D", "E", "F"]
    p0 = {u: Fraction(1 if u == "B" else 0) for u in nodes}

    def transition(dist):
        nxt = {u: Fraction(0) for u in nodes}
        for u, prob in dist.items():
            if prob:
                for v in adj[u]:
                    nxt[v] += prob / len(adj[u])
        return nxt

    p1 = transition(p0)
    p2 = transition(p1)
    ctx = {u: (p1[u] + p2[u]) / 2 for u in nodes}

    assert p1 == {
        "A": Fraction(1, 2),
        "B": Fraction(0),
        "C": Fraction(1, 2),
        "D": Fraction(0),
        "E": Fraction(0),
        "F": Fraction(0),
    }
    assert p2 == {
        "A": Fraction(1, 6),
        "B": Fraction(5, 12),
        "C": Fraction(1, 4),
        "D": Fraction(1, 6),
        "E": Fraction(0),
        "F": Fraction(0),
    }
    assert ctx == {
        "A": Fraction(1, 3),
        "B": Fraction(5, 24),
        "C": Fraction(3, 8),
        "D": Fraction(1, 12),
        "E": Fraction(0),
        "F": Fraction(0),
    }
    assert sum(p1.values()) == 1
    assert sum(p2.values()) == 1
    assert sum(ctx.values()) == 1

    # Kiểm chứng thêm bằng Monte Carlo 200.000 lượt đi
    rng = random.Random(3565)
    counts = Counter()
    trials = 200_000
    for _ in range(trials):
        s1 = rng.choice(adj["B"])
        s2 = rng.choice(adj[s1])
        chosen = s1 if rng.random() < 0.5 else s2
        counts[chosen] += 1
    for u in nodes:
        emp = counts[u] / trials
        assert abs(emp - float(ctx[u])) < 0.005, f"Monte Carlo lệch ở {u}: {emp} vs {float(ctx[u])}"
    print("[OK] Q1: Random walk step 1, step 2, context distribution & Monte Carlo verified.")


def verify_q2():
    """Bài 2: GNN hai tầng và nút mới G."""
    adj = {
        "A": ["B", "C", "G"],
        "B": ["A", "C"],
        "C": ["A", "B", "D"],
        "D": ["C", "E", "F"],
        "E": ["D", "F", "G"],
        "F": ["D", "E"],
        "G": ["A", "E"],
    }
    x = {
        "A": (Fraction(1), Fraction(0)),
        "B": (Fraction(0), Fraction(1)),
        "C": (Fraction(1), Fraction(1)),
        "D": (Fraction(2), Fraction(0)),
        "E": (Fraction(0), Fraction(2)),
        "F": (Fraction(1), Fraction(0)),
        "G": (Fraction(1), Fraction(2)),
    }
    # A và F cùng đặc trưng ban đầu
    assert x["A"] == x["F"] == (1, 0)

    def gnn_layer(h_prev, graph):
        h_next = {}
        for v, nbrs in graph.items():
            deg = len(nbrs)
            m0 = sum(h_prev[u][0] for u in nbrs) / deg
            m1 = sum(h_prev[u][1] for u in nbrs) / deg
            # Ws = [[1, 0], [0, 1]], Wn = [[1, 0], [0, -1]]
            z0 = h_prev[v][0] + m0
            z1 = h_prev[v][1] - m1
            h_next[v] = (max(Fraction(0), z0), max(Fraction(0), z1))
        return h_next

    h1 = gnn_layer(x, adj)
    assert h1["G"] == (Fraction(3, 2), Fraction(1))

    # Kiểm chứng ảnh hưởng của E tới C ở tầng 1 (không ảnh hưởng) và tầng 2 (có thể ảnh hưởng)
    orig_graph = {
        "A": ["B", "C"],
        "B": ["A", "C"],
        "C": ["A", "B", "D"],
        "D": ["C", "E", "F"],
        "E": ["D", "F"],
        "F": ["D", "E"],
    }
    x_orig = {k: x[k] for k in orig_graph}
    x_perturbed = dict(x_orig)
    x_perturbed["E"] = (Fraction(10), Fraction(2))
    h1_a = gnn_layer(x_orig, orig_graph)
    h1_b = gnn_layer(x_perturbed, orig_graph)
    assert h1_a["C"] == h1_b["C"], "E không được ảnh hưởng h_C^(1)"
    h2_a = gnn_layer(h1_a, orig_graph)
    h2_b = gnn_layer(h1_b, orig_graph)
    assert h2_a["C"] != h2_b["C"], "E có thể ảnh hưởng h_C^(2) qua E -> D -> C"

    # Minh họa cảnh báo đề bài: thay đổi tọa độ thứ 2 của E lớn hơn có thể bị ReLU cắt về 0 ở h_D^(1)
    x_dead = dict(x_orig)
    x_dead["E"] = (Fraction(0), Fraction(100))
    h1_dead = gnn_layer(x_dead, orig_graph)
    assert h1_dead["D"] == h1_a["D"], "Do ReLU cắt nhánh âm, đổi x_E[1] không làm đổi h_D^(1)"
    assert gnn_layer(h1_dead, orig_graph)["C"] == h2_a["C"]
    print("[OK] Q2: GNN h_G^(1)=(1.5, 1.0), 2-hop influence, and ReLU saturation verified.")


def verify_q3():
    """Bài 3: Kiểm chứng phân phối đồng đều trên tập con của Stratified Reservoir Sampling."""
    def stratified_reservoir(stream, k, rng):
        reservoirs = {}
        counts = {}
        for event_id, market in stream:
            counts[market] = counts.get(market, 0) + 1
            n_c = counts[market]
            if market not in reservoirs:
                reservoirs[market] = []
            if n_c <= k:
                reservoirs[market].append(event_id)
            else:
                j = rng.randrange(n_c)  # uniform in {0, ..., n_c - 1}
                if j < k:
                    reservoirs[market][j] = event_id
        return reservoirs, counts

    # Kiểm thử tính đồng đều trên mọi tập con cỡ k=2 từ n=5 phần tử mỗi thị trường
    rng = random.Random(2026)
    stream = [(f"VN_{i}", "VN") for i in range(5)] + [(f"TH_{i}", "TH") for i in range(4)]
    rng.shuffle(stream)
    k = 2
    trials = 120_000
    vn_subsets = Counter()
    th_subsets = Counter()
    for _ in range(trials):
        res, _ = stratified_reservoir(stream, k, rng)
        vn_subsets[tuple(sorted(res["VN"]))] += 1
        th_subsets[tuple(sorted(res["TH"]))] += 1

    assert len(vn_subsets) == math.comb(5, 2) == 10
    assert len(th_subsets) == math.comb(4, 2) == 6
    for sub, cnt in vn_subsets.items():
        assert abs(cnt / trials - 1 / 10) < 0.005, f"VN subset {sub} skewed: {cnt/trials}"
    for sub, cnt in th_subsets.items():
        assert abs(cnt / trials - 1 / 6) < 0.005, f"TH subset {sub} skewed: {cnt/trials}"
    print("[OK] Q3: Stratified reservoir sampling subset-uniformity verified via Monte Carlo.")


def verify_q4():
    """Bài 4: Định cỡ Bloom Filter với ngân sách 12 MiB, n = 10,000,000."""
    m_bytes = 12 * (2**20)
    m = m_bytes * 8
    n = 10_000_000
    assert m_bytes == 12_582_912
    assert m == 100_663_296
    ratio = m / n
    assert abs(ratio - 10.0663296) < 1e-12
    k_star = ratio * math.log(2)
    assert abs(k_star - 6.97744759) < 1e-6

    def fpr(k):
        return (1.0 - math.exp(-k * n / m)) ** k

    rates = {k: fpr(k) for k in range(5, 10)}
    best_k = min(rates, key=rates.get)
    assert best_k == 7
    assert abs(rates[5] - 0.00919348) < 1e-6
    assert abs(rates[6] - 0.00819523) < 1e-6
    assert abs(rates[7] - 0.00793571) < 1e-6
    assert abs(rates[8] - 0.00816811) < 1e-6
    assert abs(rates[9] - 0.00879766) < 1e-6
    assert rates[7] <= 0.01
    print("[OK] Q4: Bloom filter m=100,663,296 bits, k*=6.9774, best integer k=7 (FPR=0.7936%) verified.")


def verify_q5():
    """Bài 5: Kiểm chứng bảng vết Flajolet-Martin."""
    hashes = {
        "u1": "10110101",
        "u2": "01101100",
        "u3": "11010010",
        "u4": "10001000",
        "u5": "10101110",
    }

    def rho(bits):
        return len(bits) - len(bits.rstrip("0"))

    assert {u: rho(b) for u, b in hashes.items()} == {
        "u1": 0,
        "u2": 2,
        "u3": 1,
        "u4": 3,
        "u5": 1,
    }
    seq = ["u1", "u2", "u1", "u3", "u4", "u2", "u5", "u4", "u1"]
    R = -1
    trace = []
    for u in seq:
        r = rho(hashes[u])
        R = max(R, r)
        trace.append((u, r, R, 2**R))
    expected_R = [0, 2, 2, 2, 3, 3, 3, 3, 3]
    expected_D = [1, 4, 4, 4, 8, 8, 8, 8, 8]
    assert [t[2] for t in trace] == expected_R
    assert [t[3] for t in trace] == expected_D
    true_D = len(set(seq))
    assert true_D == 5
    rel_err = Fraction(abs(trace[-1][3] - true_D), true_D)
    assert rel_err == Fraction(3, 5)
    print("[OK] Q5: Flajolet-Martin 9-step trace (final R=3, D_hat=8, D=5, rel_err=0.6000) verified.")


def verify_q6():
    """Bài 6: Tối ưu submodular (Greedy, Lazy Greedy CELF và nghiệm tối ưu)."""
    reach = {
        "A": {1, 2, 3, 4, 7, 8, 9, 10},
        "B": {1, 2, 3, 4, 5, 6},
        "C": {7, 8, 9, 10, 11, 12},
        "D": {1, 5, 7, 11},
        "E": {2, 6, 8, 12},
    }
    k = 2

    # Greedy chuẩn phá hòa theo thứ tự bảng chữ cái
    selected = []
    covered = set()
    for _ in range(k):
        best_page = None
        best_gain = -1
        for p in sorted(reach):
            if p in selected:
                continue
            gain = len(reach[p] - covered)
            if gain > best_gain:
                best_gain = gain
                best_page = p
        selected.append(best_page)
        covered |= reach[best_page]

    assert selected == ["A", "B"]
    assert covered == {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
    assert len(covered) == 10

    # Lazy Greedy (CELF) với phá hòa bảng chữ cái chính xác
    heap = [(-len(reach[p]), p, 0) for p in sorted(reach)]
    heapq.heapify(heap)
    lazy_selected = []
    lazy_covered = set()
    recomps = 0
    for it in range(1, k + 1):
        while True:
            neg_ub, p, last_it = heapq.heappop(heap)
            if last_it == it:
                lazy_selected.append(p)
                lazy_covered |= reach[p]
                break
            recomps += 1
            gain = len(reach[p] - lazy_covered)
            heapq.heappush(heap, (-gain, p, it))

    assert lazy_selected == selected
    assert lazy_covered == covered

    # Vét cạn mọi cặp
    pair_scores = {
        (p1, p2): len(reach[p1] | reach[p2])
        for p1, p2 in combinations(sorted(reach), 2)
    }
    opt_pair = max(pair_scores, key=pair_scores.get)
    assert opt_pair == ("B", "C")
    assert pair_scores[opt_pair] == 12
    assert sum(1 for v in pair_scores.values() if v == 12) == 1
    ratio = Fraction(len(covered), pair_scores[opt_pair])
    assert ratio == Fraction(5, 6)
    assert abs(float(ratio) - 0.8333333333) < 1e-9
    assert abs((1 - 1 / math.e) - 0.6321205588) < 1e-9
    print("[OK] Q6: Greedy ({A,B}=10), Lazy Greedy match, Optimal ({B,C}=12), ratio=5/6=0.8333 verified.")


if __name__ == "__main__":
    verify_q1()
    verify_q2()
    verify_q3()
    verify_q4()
    verify_q5()
    verify_q6()
    print("\nALL CHECKS PASSED SUCCESSFULLY.")
