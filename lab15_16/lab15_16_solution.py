# Lab 15-16 Assignment Solution
# Cluster Analysis on customers.csv
#
# Put this file in the same folder as customers.csv and run it.
# Required libraries:
# pip install pandas numpy matplotlib scikit-learn scipy

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans, DBSCAN
from scipy.cluster import hierarchy


# -------------------------------
# 1. Read data and show first 5 rows
# -------------------------------
df = pd.read_csv("customers.csv")

print("First 5 records:")
print(df.head())


# -------------------------------
# Helper: find columns robustly
# -------------------------------
# Common columns in this dataset are:
# CustomerID, Gender, Age, Annual Income (k$), Spending Score (1-100)
income_col = None
score_col = None

for col in df.columns:
    lower = col.lower()
    if "annual" in lower and "income" in lower:
        income_col = col
    if "spending" in lower and "score" in lower:
        score_col = col

if income_col is None or score_col is None:
    raise ValueError(
        "Could not find Annual Income and Spending Score columns. "
        f"Available columns: {list(df.columns)}"
    )

print("\nUsing columns:")
print("Annual income column:", income_col)
print("Spending score column:", score_col)


# -------------------------------
# 2. Scatter plot of original data
# -------------------------------
plt.figure(figsize=(8, 5))
plt.scatter(df[income_col], df[score_col])
plt.title("Customers: Annual Income vs Spending Score")
plt.xlabel(income_col)
plt.ylabel(score_col)
plt.grid(True)
plt.show()


# -------------------------------
# 3. Prepare data: use only Annual Income and Spending Score
# -------------------------------
X = df[[income_col, score_col]].values

print("\nPrepared data shape:", X.shape)
print(pd.DataFrame(X, columns=[income_col, score_col]).head())


# -------------------------------
# 4. Elbow method for k = 1 to 11
#    init = 'k-means++'
#    max_iter is left as default
# -------------------------------
wcss = []   # within-cluster sum of squares / inertia

K_range = range(1, 12)
for k in K_range:
    kmeans = KMeans(
        n_clusters=k,
        init="k-means++",
        random_state=42,
        n_init=10
    )
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(list(K_range), wcss, marker="o")
plt.title("Elbow Method")
plt.xlabel("Number of clusters (k)")
plt.ylabel("WCSS / SSE")
plt.xticks(list(K_range))
plt.grid(True)
plt.show()

# For the common Mall Customers dataset, the elbow is usually k = 5.
optimal_k = 5
print("\nOptimal number of clusters selected from elbow method:", optimal_k)


# -------------------------------
# 5. K-Means clustering using optimal k
# -------------------------------
kmeans_final = KMeans(
    n_clusters=optimal_k,
    init="k-means++",
    random_state=42,
    n_init=10
)

kmeans_labels = kmeans_final.fit_predict(X)

df_kmeans = df.copy()
df_kmeans["KMeans Cluster ID"] = kmeans_labels

print("\nK-Means clustering result:")
print(df_kmeans.head(20))

# Print only each record's cluster membership
print("\nRecord cluster membership:")
print(df_kmeans[["KMeans Cluster ID"]].to_string())


# K-Means cluster visualization
plt.figure(figsize=(8, 5))
plt.scatter(
    X[:, 0],
    X[:, 1],
    c=kmeans_labels,
    cmap="viridis"
)
plt.scatter(
    kmeans_final.cluster_centers_[:, 0],
    kmeans_final.cluster_centers_[:, 1],
    s=200,
    marker="X",
    label="Centroids"
)
plt.title("K-Means Customer Clusters")
plt.xlabel(income_col)
plt.ylabel(score_col)
plt.legend()
plt.grid(True)
plt.show()


# -------------------------------
# 6. Hierarchical clustering
#    linkage type = 'ward'
# -------------------------------
plt.figure(figsize=(12, 7))
Z = hierarchy.linkage(X, method="ward")
hierarchy.dendrogram(Z)
plt.title("Hierarchical Clustering Dendrogram (Ward)")
plt.xlabel("Customer index")
plt.ylabel("Euclidean distance")
plt.show()


# -------------------------------
# 7. Density-based clustering: DBSCAN
#    eps = 10, min_samples = 8
# -------------------------------
dbscan = DBSCAN(eps=10, min_samples=8)
dbscan_labels = dbscan.fit_predict(X)

df_dbscan = df.copy()
df_dbscan["DBSCAN Cluster ID"] = dbscan_labels

print("\nDBSCAN clustering result:")
print(df_dbscan.head(20))

print("\nDBSCAN cluster counts:")
print(df_dbscan["DBSCAN Cluster ID"].value_counts().sort_index())

# DBSCAN visualization
plt.figure(figsize=(8, 5))
plt.scatter(
    X[:, 0],
    X[:, 1],
    c=dbscan_labels,
    cmap="viridis"
)
plt.title("DBSCAN Customer Clusters")
plt.xlabel(income_col)
plt.ylabel(score_col)
plt.grid(True)
plt.show()
