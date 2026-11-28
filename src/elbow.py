import pandas as pd
import numpy as np

import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from scipy.spatial.distance import cdist

# ====================================================================================


def visualize_elbow(K: range, distortions: list, inertias: list) -> bool:
    """Visualize the Elbow Method using Distortion and Inertia metrics"""

    try:
        fig, axs = plt.subplots(
            nrows=1, ncols=2,
            figsize=(14, 6)
        )
        fig.canvas.manager.set_window_title("Elbow Method")

        # --------------------------------------------
        axs[0].plot(
            K, distortions,
            marker='o',
            zorder=2
        )

        axs[0].set_title("Distortion metric")
        axs[0].set_ylabel("Distortions")

        # --------------------------------------------
        axs[1].plot(
            K, inertias,
            marker='o',
            zorder=2
        )

        axs[1].set_title("Inertia metric")
        axs[1].set_ylabel("Inertias")

        # --------------------------------------------
        for ax in axs:
            ax.set_xlabel("K Values")
            ax.set_facecolor("#eaeaf2")
            ax.tick_params(axis="both", length=0)

            for spine in ax.spines.values():
                spine.set_visible(False)

            ax.grid(True, color="white", zorder=0)

        plt.tight_layout()
        plt.show()

        return True

    except Exception as e:
        print(f"Error [visualize_elbow]: {e}")

    return False


def elbow_metrics(X: pd.DataFrame, K: range) -> list:
    """Calculate the Distortion and Inertia metrics"""

    try:
        # The average squared distance
        # between each data point and its assigned cluster center
        #
        distortions = []
        mapping1 = {}

        # the sum of squared distances
        # of each data point to its closest cluster center
        # == WCSS (Within-Cluster Sum of Squares)
        #
        inertias = []
        mapping2 = {}

        for k in K:
            kmeanModel = KMeans(n_clusters=k, random_state=42).fit(X)

            centroid = kmeanModel.cluster_centers_
            distances = np.min(cdist(
                X, centroid, 'euclidean'
            ), axis=1)
            n = X.shape[0]
            
            inertia = sum(distances**2)
            distortion = inertia / n

            inertias.append(inertia)
            distortions.append(distortion)

            mapping1[k] = distortions[-1]
            mapping2[k] = inertias[-1]

        df_mapping = pd.DataFrame({
            "K": K,
            "Distortion": list(mapping1.values()),
            "Inertia": list(mapping2.values())
        })

        print("\n=== Distortion and Inertia Values ===")
        print(
            df_mapping.to_string(
                index=False,
                formatters={
                    "Distortion": "{:,.2f}".format,
                    "Inertia": "{:,.2f}".format
                }
            )
        )

        return [distortions, inertias]

    except Exception as e:
        print(f"Error [elbow_metrics()]: {e}")

    return []
