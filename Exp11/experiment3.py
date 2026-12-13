import mlflow
import mlflow.sklearn

from mlflow import MlflowClient
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from housing_data import load_data

df = load_data()

X = df[["area", "bedrooms", "age"]]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("House_Price_Model_Comparison")

models = {
    "LinearRegression": LinearRegression(),

    "RidgeRegression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", Ridge(alpha=1.0))
    ]),

    "RandomForest": RandomForestRegressor(
        n_estimators=100,
        max_depth=8,
        random_state=42
    )
}

model_uris = {}

for name, model in models.items():

    with mlflow.start_run(run_name=name) as run:

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        rmse = mean_squared_error(y_test, predictions) ** 0.5
        r2 = r2_score(y_test, predictions)

        mlflow.log_param("model_name", name)
        mlflow.log_metric("RMSE", rmse)
        mlflow.log_metric("R2", r2)

        model_info = mlflow.sklearn.log_model(
            sk_model=model,
            name="model",
            skops_trusted_types=["sklearn.tree._tree.Tree"]
        )
        model_uris[run.info.run_id] = model_info.model_uri

        print(name, "RMSE:", round(rmse, 2),
              "R2:", round(r2, 4))

client = MlflowClient()

experiment = client.get_experiment_by_name(
    "House_Price_Model_Comparison"
)
if experiment is None:
    raise RuntimeError("Experiment 'House_Price_Model_Comparison' not found.")

runs = client.search_runs(
    experiment_ids=[experiment.experiment_id],
    order_by=["metrics.RMSE ASC"],
    max_results=100
)

best_run = runs[0]

print("Best Run ID:", best_run.info.run_id)
print("Best RMSE:", best_run.data.metrics["RMSE"])
print("Best Parameters:", best_run.data.params)

model_uri = model_uris.get(
    best_run.info.run_id,
    f"runs:/{best_run.info.run_id}/model"
)

registered_model = mlflow.register_model(
    model_uri=model_uri,
    name="HousePricePredictor"
)

print("Registered Model:", registered_model.name)
print("Model Version:", registered_model.version)