from data import get_training_data, symptom_names, disease_names, NUM_SYMPTOMS
from decision_tree import DecisionTreeModel
from logistic_regression import LogisticRegressionModel
from bfs import BFSReasoner
from expert_system import ExpertSystem
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def main():
    features, labels = get_training_data()

    # Train models
    dt = DecisionTreeModel()
    dt.train(features, labels)

    lr = LogisticRegressionModel()
    lr.train(features, labels)

    bfs_reasoner = BFSReasoner()
    es = ExpertSystem()

    # Get user symptoms
    user_symptoms = []
    print("Enter symptoms (0 or 1 for each):")
    for i in range(NUM_SYMPTOMS):
        while True:
            try:
                val = int(input(f"{symptom_names[i]}: "))
                if val in [0, 1]:
                    user_symptoms.append(val)
                    break
                else:
                    print("Please enter 0 or 1.")
            except ValueError:
                print("Invalid input. Please enter 0 or 1.")

    # Predictions
    dt_pred = dt.predict(user_symptoms)
    lr_pred = lr.predict(user_symptoms)
    bfs_pred = bfs_reasoner.reason(user_symptoms, features, labels)

    print(f"Decision Tree Prediction: {disease_names[dt_pred]}")
    print(f"Logistic Regression Prediction: {disease_names[lr_pred]}")
    print(f"BFS Reasoning Prediction: {disease_names[bfs_pred]}")
    print(es.recommend(user_symptoms))

    # Evaluation on training data
    dt_preds = [dt.predict(feat) for feat in features]
    lr_preds = [lr.predict(feat) for feat in features]

    print("\nEvaluation Metrics (on training data):")
    print(f"Decision Tree Accuracy: {accuracy_score(labels, dt_preds):.2f}")
    print(f"Decision Tree Precision: {precision_score(labels, dt_preds, average='macro'):.2f}")
    print(f"Decision Tree Recall: {recall_score(labels, dt_preds, average='macro'):.2f}")
    print(f"Decision Tree F1-Score: {f1_score(labels, dt_preds, average='macro'):.2f}")

    print(f"Logistic Regression Accuracy: {accuracy_score(labels, lr_preds):.2f}")
    print(f"Logistic Regression Precision: {precision_score(labels, lr_preds, average='macro'):.2f}")
    print(f"Logistic Regression Recall: {recall_score(labels, lr_preds, average='macro'):.2f}")
    print(f"Logistic Regression F1-Score: {f1_score(labels, lr_preds, average='macro'):.2f}")

if __name__ == "__main__":
    main()