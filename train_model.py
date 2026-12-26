
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import joblib

df = pd.read_csv("floodguard_dataset.csv")

features = df.groupby(["lat", "lon"])["precipitation"].agg(
    mean_rainfall="mean",
    max_rainfall="max",
    total_rainfall="sum"
).reset_index()

X = features[["mean_rainfall", "max_rainfall", "total_rainfall"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = KMeans(n_clusters=3, random_state=42, n_init=10)
features["rainfall_cluster"] = model.fit_predict(X_scaled)

joblib.dump(model, "floodguard_model.pkl")
joblib.dump(scaler, "scaler.pkl")

features.to_csv("rainfall_clusters.csv", index=False)

print("MODEL TRAINED SUCCESSFULLY!")
print("Locations analyzed:", len(features))
print(features.head())
print("\nCluster counts:")
print(features["rainfall_cluster"].value_counts())

