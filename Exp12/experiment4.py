import sys
from pathlib import Path

exp11 = Path(__file__).resolve().parent.parent / "Exp11"
sys.path.insert(0, str(exp11))

import mlflow
import mlflow.sklearn

from mlflow import MlflowClient
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from housing_data import load_data

mlflow.set_tracking_uri(f"sqlite:///{(exp11 / 'mlflow.db').as_posix()}")

client = MlflowClient()

experiment = client.get_experiment_by_name(
    "House_Price_Model_Comparison"
)

if experiment is None:
    raise ValueError(
        "Run Experiment 3 before executing Experiment 4."
    )

runs = client.search_runs(
    experiment_ids=[experiment.experiment_id],
    order_by=["metrics.RMSE ASC"],
    max_results=100
)

if not runs:
    raise ValueError("No experiment runs were found.")

best_run = runs[0]

print("Run ID:", best_run.info.run_id)
print("Parameters:", best_run.data.params)
print("Recorded RMSE:", best_run.data.metrics["RMSE"])
print("Recorded R2:", best_run.data.metrics["R2"])

model_uri = f"runs:/{best_run.info.run_id}/model"

saved_model = mlflow.sklearn.load_model(model_uri)

print("Saved model loaded successfully.")

df = load_data()

X = df[["area", "bedrooms", "age"]]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

predictions = saved_model.predict(X_test)

rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("Reproduced RMSE:", round(rmse, 2))
print("Reproduced R2:", round(r2, 4))

print("Original RMSE:",
      round(best_run.data.metrics["RMSE"], 2))

print("Original R2:",
      round(best_run.data.metrics["R2"], 4))

versions = client.search_model_versions(
    "name='HousePricePredictor'"
)

for version in versions:
    print(
        "Model:", version.name,
        "Version:", version.version,
        "Run ID:", version.run_id
    )