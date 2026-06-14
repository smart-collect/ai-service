import pandas as pd
import numpy as np
import pickle
import json
from pathlib import Path
from datetime import datetime
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.preprocessing import StandardScaler

from app.ml.feature_engineering import history_to_features

DATA_PATH = Path("data/training/fill_history.csv")
MODEL_PATH = Path("models/fill_predictor.pkl")
METADATA_PATH = Path("models/metadata.json")


def train():
    if not DATA_PATH.exists():
        print(f"Fichier {DATA_PATH} introuvable.")
        return

    df = pd.read_csv(DATA_PATH)
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Features
    df['hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.dayofweek
    df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)
    df['trend_24h'] = df['fill_level'].diff(24).fillna(0)
    df['avg_fill_per_hour'] = df.groupby('hour')['fill_level'].transform('mean')
    df['is_raining'] = 0

    feature_cols = ['hour', 'day_of_week', 'is_weekend',
                    'fill_level', 'avg_fill_per_hour', 'trend_24h', 'is_raining']
    target_col = 'fill_level'

    X = df[feature_cols].fillna(0)
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    models = {
        'RandomForest': RandomForestRegressor(n_estimators=100, random_state=42),
        'GradientBoosting': GradientBoostingRegressor(random_state=42),
        'LinearRegression': LinearRegression()
    }

    best_model = None
    best_rmse = float('inf')
    best_name = ''

    for name, model in models.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, preds))
        mae = mean_absolute_error(y_test, preds)
        print(f"{name} - RMSE: {rmse:.2f}, MAE: {mae:.2f}")

        if rmse < best_rmse:
            best_rmse = rmse
            best_model = model
            best_name = name

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(best_model, f)

    metadata = {
        "version": "1.0.0",
        "model": best_name,
        "rmse": best_rmse,
        "training_date": datetime.now().isoformat()
    }
    with open(METADATA_PATH, "w") as f:
        json.dump(metadata, f)

    print(f"Meilleur modèle: {best_name} sauvegardé !")


if __name__ == "__main__":
    train()