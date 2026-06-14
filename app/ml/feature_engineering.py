import pandas as pd
import numpy as np
from typing import List


def history_to_features(history: List[dict]) -> pd.DataFrame:
    if not history:
        return pd.DataFrame()

    df = pd.DataFrame(history)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values('timestamp')

    features = {}

    latest = df.iloc[-1]
    features['hour'] = latest['timestamp'].hour
    features['day_of_week'] = latest['timestamp'].dayofweek
    features['is_weekend'] = int(latest['timestamp'].dayofweek >= 5)
    features['fill_level'] = latest['fill_level']

    features['avg_fill_per_hour'] = df.groupby(
        df['timestamp'].dt.hour
    )['fill_level'].mean().get(latest['timestamp'].hour, 0)

    last_24h = df[df['timestamp'] >= latest['timestamp'] - pd.Timedelta(hours=24)]
    if len(last_24h) > 1:
        features['trend_24h'] = (
            last_24h['fill_level'].iloc[-1] - last_24h['fill_level'].iloc[0]
        )
    else:
        features['trend_24h'] = 0.0

    features['is_raining'] = 0

    return pd.DataFrame([features])
