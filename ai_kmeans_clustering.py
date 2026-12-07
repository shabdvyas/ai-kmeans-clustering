"""AI K-Means Clustering — k-means clustering from scratch on 2D points.
Stdlib only, no NumPy."""
import argparse, math, random

POINTS = [(1, 2), (1, 4), (2, 3), (8, 8), (9, 7), (8, 9), (5, 1), (6, 2), (5, 3), (9, 9), (2, 2), (7, 8)]

def distance(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

def kmeans(points, k=3, max_iters=100, seed=42):
    rng = random.Random(seed)
    centroids = rng.sample(points, k)
    for _ in range(max_iters):
        clusters = [[] for _ in range(k)]
        for p in points:
            clusters[min(range(k), key=lambda i: distance(p, centroids[i]))].append(p)
        new = []
        for i, c in enumerate(clusters):
            if c:
                new.append((sum(x for x, _ in c) / len(c), sum(y for _, y in c) / len(c)))
            else:
                new.append(centroids[i])
        if all(distance(new[i], centroids[i]) < 1e-6 for i in range(k)):
            centroids = new; break
        centroids = new
    return centroids, clusters

def main():
    p = argparse.ArgumentParser(description="AI K-Means Clustering")
    p.add_argument("--k", type=int, default=3)
    args = p.parse_args()
    centroids, clusters = kmeans(POINTS, k=args.k)
    print(f"AI K-Means Clustering (k={args.k})")
    for i, (c, pts) in enumerate(zip(centroids, clusters)):
        print(f"Cluster {i + 1}: centroid=({c[0]:.2f}, {c[1]:.2f}) points={pts}")

if __name__ == "__main__":
    main()
