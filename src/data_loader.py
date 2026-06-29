import pandas as pd

def load_data():
    # Load the dataset
    df = pd.read_csv("dataset/diabetes.csv")

    # Features (input variables)
    X = df.drop("Outcome", axis=1)

    # Target variable
    y = df["Outcome"]

    return X, y