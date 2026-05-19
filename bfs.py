from collections import deque

class BFSReasoner:
    def reason(self, user_symptoms, features, labels):
        # Simple BFS to find closest match
        min_distance = float('inf')
        best_label = None
        for i, feat in enumerate(features):
            distance = sum(a != b for a, b in zip(user_symptoms, feat))
            if distance < min_distance:
                min_distance = distance
                best_label = labels[i]
        return best_label