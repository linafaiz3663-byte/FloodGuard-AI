
import pandas as pd

df = pd.read_csv("rainfall_clusters.csv")

print("FLOODGUARD AI MODEL RESULTS")
print("--------------------------")

print("\nCluster rainfall averages:")
print(df.groupby("rainfall_cluster")["mean_rainfall"].mean())

print("\nCluster maximum rainfall:")
print(df.groupby("rainfall_cluster")["max_rainfall"].mean())

print("\nCluster distribution:")
print(df["rainfall_cluster"].value_counts())
