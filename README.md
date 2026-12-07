# AI K-Means Clustering

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![AI](https://img.shields.io/badge/AI-Machine%20Learning-orange)

Cluster 2D data points into groups with the k-means algorithm implemented from scratch — random initialisation, Euclidean distance, and centroid updates until convergence.

## Features

- K-means implemented from scratch (no NumPy)
- Euclidean distance and iterative centroid updates
- Configurable number of clusters with `--k`
- Deterministic results via a fixed random seed

## How to Run

```bash
python3 ai_kmeans_clustering.py
python3 ai_kmeans_clustering.py --k 2
```

No extra packages are needed — Python 3.8+ standard library only. No API keys required.

## Example Output

```
AI K-Means Clustering (k=3)
Cluster 1: centroid=(5.33, 2.00) points=[(5, 1), (6, 2), (5, 3)]
Cluster 2: centroid=(8.20, 8.20) points=[(8, 8), (9, 7), (8, 9), (9, 9), (7, 8)]
Cluster 3: centroid=(1.50, 2.75) points=[(1, 2), (1, 4), (2, 3), (2, 2)]
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
