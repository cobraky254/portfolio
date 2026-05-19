from sklearn.linear_model import LogisticRegression
import numpy as np

class LogisticRegressionModel:
    def __init__(self):
        self.model = LogisticRegression(max_iter=1000)

    def train(self, features, labels):
        self.model.fit(np.array(features), np.array(labels))

    def predict(self, features):
        return self.model.predict([features])[0]