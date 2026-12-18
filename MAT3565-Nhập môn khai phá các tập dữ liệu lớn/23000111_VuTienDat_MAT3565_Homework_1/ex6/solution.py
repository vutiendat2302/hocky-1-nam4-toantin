import csv
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def load():
    with (HERE / "hw06_ratings.csv").open() as f:
        header, *rows = csv.reader(f)
    users = [row[0] for row in rows]
    items = header[1:]
    ratings = np.array([[float(x) if x else np.nan for x in row[1:]] for row in rows])
    with (HERE / "hw06_holdout.csv").open() as f:
        test = [(users.index(row["user"]), items.index(row["item"]))
                for row in csv.DictReader(f)]
    return ratings, users, items, test


def fit(ratings):
    known = np.isfinite(ratings)
    means = np.array([sum(row[mask]) / mask.sum() if mask.any() else np.nan
                      for row, mask in zip(ratings, known)])
    delta = ratings - means[:, None]
    sim = np.zeros((len(means), len(means)))
    for u in range(len(means)):
        for v in range(u + 1):
            common = known[u] & known[v]
            x, y = delta[u, common], delta[v, common]
            denom = np.linalg.norm(x) * np.linalg.norm(y)
            if common.sum() >= 2 and denom > 0:
                sim[u, v] = sim[v, u] = (x @ y) / denom
    return means, sim


def predict(ratings, means, sim, u, i):
    # Hàng theo thứ tự U1 đến U6. Chỉ giữ người đã chấm mục i.
    valid = [v for v in range(len(means)) if v != u and sim[u, v] > 0
             and np.isfinite(ratings[v, i])]
    neighbors = sorted(valid, key=lambda v: (-sim[u, v], v))[:2]
    terms = [sim[u, v] * (ratings[v, i] - means[v]) for v in neighbors]
    score = means[u]
    if neighbors:
        score += sum(terms) / sum(sim[u, v] for v in neighbors)
    return np.clip(score, 1, 5), neighbors, terms


def main():
    ratings, users, items, test = load()
    np.set_printoptions(precision=6)
    means, sim = fit(ratings)
    print("1. Trung bình", means, "\nTương đồng với U1", sim[0, 1:])
    print("2. Dự đoán cho U1")
    predictions = {}
    for item in ("D", "F"):
        score, ids, terms = predict(ratings, means, sim, 0, items.index(item))
        predictions[item] = score
        print(item, [users[v] for v in ids], np.array(terms), score, "Mốc", means[0])
    print("Thứ tự", sorted(predictions, key=predictions.get, reverse=True))

    train = ratings.copy()
    for u, i in test:
        train[u, i] = np.nan
    means, sim = fit(train)
    print("3. Huấn luyện lại\n", train, "\nTrung bình", means, "\nTương đồng\n", sim)
    scores, baseline = [], []
    for u, i in test:
        score, ids, terms = predict(train, means, sim, u, i)
        scores.append(score)
        baseline.append(means[u])
        print(users[u], items[i], [users[v] for v in ids], np.array(terms), score)
    truth = np.array([ratings[u, i] for u, i in test])
    for name, values in [("CF", scores), ("User mean", baseline)]:
        errors = np.array(values) - truth
        print(name, "MAE", np.mean(abs(errors)), "RMSE", np.sqrt(np.mean(errors**2)))
    print("4. Kiểm tra không có hàng xóm và mẫu số bằng 0")
    example = np.array([[3., 3., np.nan], [1., 2., 4.]])
    mu, s = fit(example)
    assert s[0, 1] == 0 and predict(example, mu, s, 0, 2)[0] == 3


if __name__ == "__main__":
    main()
