import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(df):
    # failure_rate per user
    user_stats = df.groupby('user_id').status.apply(lambda x: (x=="FAILURE").mean())
    features = user_stats.values.reshape(-1,1)

    model = IsolationForest(contamination=0.1, random_state=42)
    preds = model.fit_predict(features)

    anomalies = user_stats[preds == -1]
    return anomalies.index.tolist()
