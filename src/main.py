import pandas as pd
from sklearn.preprocessing import StandardScaler

from data_access import csv_to_db, query_execution
from elbow import elbow_metrics, visualize_elbow
from visualization import visualize_distribution, visualize_cluster

# ====================================================================================


def load_data() -> pd.DataFrame:
    """Loads customer data from the database."""

    try:
        if not csv_to_db(
            csv_file="config/customers.csv",
            table_name="customers"
        ):
            raise TypeError("Failed to create the 'customers table' !")

        # --------------------------------------------

        query = "SELECT * FROM customers;"
        if (data := query_execution(query)).empty:
            raise TypeError("Failed to execute SQL query !")

        print("\n=== Data Retrieved from Database ===")
        print(data)

        return data

    except Exception as e:
        print(f"Error [load_data()]: {e}")

    return pd.DataFrame()


def data_standardization(df: pd.DataFrame()) -> pd.DataFrame():
    """Standardizes the numerical features
    of a DataFrame using StandardScaler."""

    try:
        # Standardization
        #
        sc = StandardScaler()
        scaled = sc.fit_transform(df)
        X = pd.DataFrame(scaled, columns=df.columns)

        print("\n=== Standardized Data ===")
        print(X)

        if not visualize_distribution(X):
            raise TypeError("Failed to visualize data.")

        return X

    except Exception as e:
        print(f"Error [data_standardization()]: {e}")

    return pd.DataFrame()


def elbow_method(X: pd.DataFrame, K: range) -> list:
    """Calculates and visualizes the elbow method metrics."""

    try:
        metrics = elbow_metrics(X, K)
        if not (
            len(metrics) == 2 and
            metrics[0] and metrics[1]
        ):
            raise TypeError("Failed to calculate the elbow method metrics.")

        # --------------------------------------------

        distortions, inertias = metrics
        if not visualize_elbow(K, distortions, inertias):
            raise TypeError("Failed to visualize the elbow method.")

        return inertias

    except Exception as e:
        print(f"Error [elbow_method()]: {e}")

    return []


def apply_k_means(X: pd.DataFrame, K: range, WCSS: list) -> None:
    """Applies K-Means clustering using the selected optimal K."""

    try:
        print("\n=== K-Means with Optimal K ===")
        optimal_k = input("Select the optimal K: ")

        if not (
            optimal_k.isnumeric()
            and int(optimal_k) in K
        ):
            raise TypeError(
                "Please select a number " +
                f"from {min(list(K))} to {max(list(K))}."
            )

        # --------------------------------------------

        if not visualize_cluster(X, K, WCSS, int(optimal_k)):
            raise TypeError("Failed to visualize the clustered data.")

    except Exception as e:
        print(f"Error [apply_k_means()]: {e}")


def main() -> None:
    """K-Means Clustering"""

    try:
        # ----- Step 1: Load and select data -----
        #
        if (data := load_data()).empty:
            return

        df = data[["frequency", "monetary"]]
        print("\n=== Selected Features ===")
        print(df)

        # ----- Step 2: Standardize data -----
        #
        if (X := data_standardization(df)).empty:
            return
        K = range(1, 11)

        # ----- Step 3: Apply the elbow method -----
        #
        if not (WCSS := elbow_method(X, K)):
            return

        # ----- Step 4: Apply K-Means clustering -----
        #
        apply_k_means(X, K, WCSS)

    except Exception as e:
        print(f"Error [main()]: {e}")

    return


if __name__ == '__main__':
    main()
