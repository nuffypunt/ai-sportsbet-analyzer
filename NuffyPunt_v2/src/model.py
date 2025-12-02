# Placeholder ML pipeline: simple logistic regression trainer & predictor.
import os
import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.joblib")

def train_dummy_model():
    # Create a dummy model that predicts slight home advantage
    X = np.random.randn(1000, 5)
    y = (X[:,0] + 0.2 > 0).astype(int)
    clf = LogisticRegression()
    clf.fit(X, y)
    joblib.dump(clf, MODEL_PATH)
    return clf

def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    else:
        return train_dummy_model()

MODEL = load_model()

def predict_probs(teams):
    # Generate dummy features - replace with real features later
    import numpy as np
    feat = np.random.randn(1,5)
    p = MODEL.predict_proba(feat)[0][1]
    # Return as Home/Away
    p = float(p)
    return {"Home": p, "Away": 1.0 - p}
