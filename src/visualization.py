import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans

# ====================================================================================


def visualize_distribution(X: pd.DataFrame) -> bool:
    """Visualize the data distribution"""

    try:
        plt.figure(
            num="Data Visualization",
            figsize=(12, 7)
        )
        plt.scatter(
            X.iloc[:, 0],
            X.iloc[:, 1],
            marker='o',
            edgecolor="white",
            linewidth=1,
            zorder=2,
        )

        ax = plt.gca()
        ax.set_facecolor("#eaeaf2")
        ax.tick_params(axis='both', length=0)

        for spine in ax.spines.values():
            spine.set_visible(False)

        plt.grid(True, color="white", zorder=0)

        plt.title("Dataset")
        plt.xlabel("Frequency")
        plt.ylabel("Monetary")

        plt.tight_layout()
        plt.show()

        return True

    except Exception as e:
        print(f"Error [visualize_distribution()]: {e}")

    return False


def visualize_cluster(
    X: pd.DataFrame, K: range,
    inertias: list, optimal_k: int
) -> bool:
    """Visualize the Elbow Method and
    the clustered data using the optimal K"""

    try:
        kmeans = KMeans(
            n_clusters=optimal_k,
            init='k-means++',
            random_state=42
        )
        y_kmeans = kmeans.fit_predict(X)

        # --------------------------------------------
        fig, axs = plt.subplots(
            nrows=1, ncols=2,
            figsize=(14, 6)
        )
        fig.canvas.manager.set_window_title("Clustered Data Visualization")

        # --------------------------------------------
        axs[0].plot(
            K,
            inertias,
            marker='o',
            zorder=2
        )

        axs[0].set_title("The Elbow Method")
        axs[0].set_xlabel("Number of Clusters (k)")
        axs[0].set_ylabel("Within-Cluster Sum of Squares (WCSS)")

        axs[0].axvline(
            x=optimal_k,
            linewidth=1,
            linestyle="--",
            color='red',
            label='Elbow Point'
        )

        # --------------------------------------------
        axs[1].scatter(
            X.iloc[:, 0],
            X.iloc[:, 1],
            c=y_kmeans,
            marker='o',
            edgecolor="white",
            cmap='viridis',
            linewidth=1,
            zorder=1,
        )
        axs[1].scatter(
            kmeans.cluster_centers_[:, 0],
            kmeans.cluster_centers_[:, 1],
            c='red',
            marker='o',
            edgecolor='k',
            linewidth=1,
            s=100,
            zorder=2,
            label='Centroids',
        )

        axs[1].set_title(f"K-means Clustering (k={optimal_k})")
        axs[1].set_xlabel("Frequency")
        axs[1].set_ylabel("Monetary")

        # --------------------------------------------
        for ax in axs:
            ax.set_facecolor("#eaeaf2")
            ax.tick_params(axis="both", length=0)

            for spine in ax.spines.values():
                spine.set_visible(False)

            ax.legend()
            ax.grid(True, color="white", zorder=0)

        plt.tight_layout()
        plt.show()

        return True

    except Exception as e:
        print(f"Error [visualize_cluster()]: {e}")

    return False
