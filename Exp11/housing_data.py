import pandas as pd
import numpy as np

def load_data():
    np.random.seed(42)
    area = np.random.randint(500, 3000, 100)
    bedrooms = np.random.randint(1, 5, 100)
    age = np.random.randint(0, 30, 100)

    price = area * 3000 + bedrooms * 50000 - age * 10000

    return pd.DataFrame({
        "area": area,
        "bedrooms": bedrooms,
        "age": age,
        "price": price
    })