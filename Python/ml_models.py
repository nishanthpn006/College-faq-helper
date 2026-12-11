from itertools import permutations

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score, silhouette_score


def cluster_accuracy(true_labels, cluster_labels):
    classes = sorted(set(true_labels))
    clusters = sorted(set(cluster_labels))
    best_accuracy = 0

    for permutation in permutations(classes):
        mapping = dict(zip(clusters, permutation))
        predicted_labels = [
            mapping[cluster]
            for cluster in cluster_labels
        ]

        accuracy = accuracy_score(
            true_labels,
            predicted_labels
        )

        best_accuracy = max(best_accuracy, accuracy)

    return best_accuracy


data = load_iris()
X = data.data
y = data.target

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


models = {
    "KNN": make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ),

    "SVM": make_pipeline(
        StandardScaler(),
        SVC()
    )
}


print("Supervised model accuracy results")

for name, model in models.items():
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    print(f"{name}: {accuracy * 100:.2f}%")


print("\nK-Means results")

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(X_scaled)

kmeans_accuracy = cluster_accuracy(y, clusters)
silhouette = silhouette_score(X_scaled, clusters)

print(f"K-Means accuracy: {kmeans_accuracy * 100:.2f}%")
print(f"K-Means silhouette score: {silhouette:.2f}")