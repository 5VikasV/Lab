import joblib

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from housing_data import load_data

df = load_data()

X = df[["area", "bedrooms", "age"]]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

joblib.dump(model, "model.pkl")

print("Model trained and saved successfully.")