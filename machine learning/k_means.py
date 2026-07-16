# given N data points we want to divide them into k groups based on their relative proximity to k "centroids".
# One common way is to start with k random centroids (out of the N points), and iteratively update them till convergence.
#
# Assignment step:
# assign every point to the nearest centroid.
#
# Update step:
# recompute each centroid as the mean of all assigned points.
#
# Repeat until convergence (centroids stop moving significantly).


# Q1: What would you do for a billion high-dimensional points (e.g. 1024d)?

# - Mini-batch K-Means:
#   update centroids using small random batches instead of the full dataset.
#
# - Distributed computation:
#   use Spark / MapReduce / GPU clusters.
#
# - Dimensionality reduction:
#   PCA / random projections before clustering.
#
# - Approximate nearest neighbors:
#   avoid exact distance computation against all centroids.
#
# - Better initialization:
#   K-Means++ reduces convergence iterations.
#
# - Vectorized / GPU computation:
#   distance computations are highly parallelizable.


# Q2: What issues arise in very high dimensions?

# - Curse of dimensionality:
#   distances become less informative.
#
# - Most points become similarly far from each other.
#
# - Euclidean distance loses discriminative power.
#
# - Noise dimensions dominate the metric.
#
# - Computation and memory become expensive:
#   O(N * K * D)


# Q3: How would you adapt K-Means into EM?

# K-Means can be viewed as a special case of EM for Gaussian Mixture Models (GMMs).

# Main differences:

# 1. Hard vs soft assignments
#
# K-Means:
# each point belongs to exactly one cluster.
#
# EM / GMM:
# each point gets probabilities of belonging to each cluster.


# 2. Update rule
#
# K-Means:
# centroid = arithmetic mean of assigned points.
#
# EM:
# update Gaussian parameters:
# - mean
# - covariance
# - mixture weights


# 3. Cluster shape
#
# K-Means:
# assumes spherical equal-size clusters.
#
# EM / GMM:
# can model elliptical clusters with different covariances.


# 4. Objective
#
# K-Means:
# minimizes within-cluster squared distances.
#
# EM:
# maximizes likelihood of the probabilistic model.

# Time and Space Complexity
# n = #points, k = #clusters, d = dimension of point, T = #iterations
# The main cost in each iteration is computing the distance from every point to every centroid. O(n*k*d)
# So for T iterations we get O(T*n*k*d)
# Space: O(n*d) storing the points, O(k*d) storing centroids, O(n*k) storing distance matrix,O(n) storing labels
# O(n*d + k*d + n*k) = O(n*d + k*d) = O(d*(n+k))

from sklearn.datasets import make_blobs
import numpy as np
import matplotlib.pyplot as plt

def plot_clusters(X, centroids, clusters):
    # Time: O(n + k) to plot points (matplotlib overhead aside)
    # Space: O(1) extra (besides inputs)
    colors = ['b', 'g', 'r', 'c', 'm', 'y', 'k']
    for i in range(k):
        plt.scatter(centroids[i][0], centroids[i][1], s=300, c=colors[i], marker='o', label=f'Centroid {i + 1}')
        cluster_points = np.array(clusters[i])
        plt.scatter(cluster_points[:, 0], cluster_points[:, 1], c=colors[i], label=f'Cluster {i + 1}')

    plt.scatter(X[:, 0], X[:, 1], c='gray', alpha=0.2)
    plt.legend()
    plt.show()


import numpy as np


class KMeans:
    def __init__(self, k, max_iterations, points, epsilon=1e-6):
        self.k = k
        self.max_iterations = max_iterations
        self.points = points
        self.epsilon = epsilon

        if len(points) < k:
            raise ValueError(
                f"number of points = {len(points)} is less than number of clusters {k}"
            )

        self.centroids = points[np.random.choice(points.shape[0], k, replace=False)]
        self.labels = None

    def update_centroids(self):
        # self.points:    (n, d)
        # self.centroids: (k, d)

        # Compute distance from every point to every centroid
        # diff: (n, k, d)
        diff = self.points[:, None, :] - self.centroids[None, :, :]

        # distances: (n, k)
        distances = np.linalg.norm(diff, axis=2)

        # labels: (n,)
        # labels[j] = closest cluster index for point j
        self.labels = np.argmin(distances, axis=1)

        # Compute new centroids
        new_centroids = []
        for i in range(self.k):
            cluster_points = self.get_cluster_points(i)
            centroid = cluster_points.mean(axis=0) if len(cluster_points) > 0 else self.centroids[i]
            new_centroids.append(centroid)
        return np.array(new_centroids)

    def fit(self):
        for _ in range(self.max_iterations):
            new_centroids = self.update_centroids()
            movement = np.linalg.norm(new_centroids - self.centroids)
            self.centroids = new_centroids
            if movement < self.epsilon:
                break

    def get_centroids(self):
        return self.centroids

    def get_labels(self):
        return self.labels

    def get_cluster_points(self, cluster_idx):
        return self.points[self.labels == cluster_idx]

    def get_clusters_to_points(self):
        return [self.get_points_of_cluster(i) for i in range(self.k)]


X, _ = make_blobs(n_samples=300, centers=4, cluster_std=0.60, random_state=0)
k = 4
max_iterations = 50


k_means = KMeans(k=4, max_iterations=50, points=X)
k_means.fit()

plot_clusters(
    X,
    k_means.get_centroids(),
    k_means.get_clusters_to_points()
)
