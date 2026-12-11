
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


# Load Iris dataset
iris = load_iris()
X = iris.data


# Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


# Calculate inertia for different cluster counts
inertia_values = []

for k in range(1, 11):

    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    kmeans.fit(X_scaled)

    inertia_values.append(kmeans.inertia_)


# Plot Elbow Method
plt.figure(figsize=(8, 5))

plt.plot(
    range(1, 11),
    inertia_values,
    marker="o"
)

plt.title("K-Means Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")

plt.show()


# Train final K-Means model with 3 clusters
final_model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

clusters = final_model.fit_predict(X_scaled)

print("K-Means clustering completed!")
print("Cluster labels:", clusters[:20])
