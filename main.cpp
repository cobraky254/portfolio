#include <iostream>
#include <vector>
#include <string>
#include "data.h"
#include "decision_tree.h"
#include "logistic_regression.h"
#include "bfs.h"
#include "expert_system.h"

int main() {
    TrainingData data = getTrainingData();

    // Train models
    DecisionTree dt;
    dt.train(data.features, data.labels);

    LogisticRegression lr;
    lr.train(data.features, data.labels, FLU); // Train for Flu as example

    BFSReasoner bfs;

    ExpertSystem es;

    // Get user symptoms
    std::vector<int> userSymptoms(NUM_SYMPTOMS);
    std::cout << "Enter symptoms (0 or 1 for each):\n";
    for (int i = 0; i < NUM_SYMPTOMS; ++i) {
        std::cout << symptomNames[i] << ": ";
        std::cin >> userSymptoms[i];
    }

    // Predictions
    int dtPred = dt.predict(userSymptoms);
    int lrPred = lr.predict(userSymptoms); // This is binary, adjust
    int bfsPred = bfs.reason(userSymptoms, data);

    std::cout << "Decision Tree Prediction: " << diseaseNames[dtPred] << std::endl;
    std::cout << "Logistic Regression Prediction: " << (lrPred ? "Flu" : "Not Flu") << std::endl;
    std::cout << "BFS Reasoning Prediction: " << diseaseNames[bfsPred] << std::endl;
    std::cout << es.recommend(userSymptoms) << std::endl;

    // Simple evaluation on training data
    int correct = 0;
    for (size_t i = 0; i < data.labels.size(); ++i) {
        if (dt.predict(data.features[i]) == data.labels[i]) correct++;
    }
    double accuracy = static_cast<double>(correct) / data.labels.size();
    std::cout << "Training Accuracy (DT): " << accuracy << std::endl;

    return 0;
}
