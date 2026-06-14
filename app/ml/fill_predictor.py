import pickle
import numpy as np
import pandas as pd
from pathlib import Path

MODEL_PATH = Path("models/fill_predictor.pkl")


class FillPredictor:
    def __init__(self):
        self.model = None
        self.load_model()

    def load_model(self):
        if MODEL_PATH.exists():
            with open(MODEL_PATH, "rb") as f:
                self.model = pickle.load(f)

    def predict(self, features: pd.DataFrame) -> float:
        if self.model is None:
            # Fallback régression linéaire simple
            if 'trend_24h' in features.columns:
                trend = features['trend_24h'].iloc[0]
                fill = features['fill_level'].iloc[0]
                return min(100.0, fill + trend)
            return 50.0

        prediction = self.model.predict(features)
        return float(np.clip(prediction[0], 0, 100))
