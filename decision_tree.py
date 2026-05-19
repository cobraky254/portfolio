from sklearn.tree import DecisionTreeClassifier
import numpy as np

class DecisionTreeModel:
    def __init__(self):
        self.model = DecisionTreeClassifier()

    def train(self, features, labels):
        self.model.fit(np.array(features), np.array(labels))

    def predict(self, features):
        return self.model.predict([features])[0]