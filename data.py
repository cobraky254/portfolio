from enum import Enum

class Symptom(Enum):
    FEVER = 0
    COUGH = 1
    SORE_THROAT = 2
    FATIGUE = 3
    HEADACHE = 4
    BODY_ACHE = 5
    LOSS_OF_TASTE = 6
    SHORTNESS_OF_BREATH = 7
    CHEST_PAIN = 8
    RUNNY_NOSE = 9
    SNEEZING = 10
    RASH = 11
    DIARRHEA = 12
    NAUSEA = 13

NUM_SYMPTOMS = len(Symptom)

class Disease(Enum):
    COLD = 0
    FLU = 1
    COVID = 2
    BRONCHITIS = 3
    PNEUMONIA = 4
    STREP_THROAT = 5
    ALLERGIES = 6
    CHICKENPOX = 7

NUM_DISEASES = len(Disease)

# Extended training data with more diseases and symptoms
def get_training_data():
    features = [
        # Cold (symptoms: cough, sore throat, runny nose, sneezing)
        [0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0],
        [0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
        [0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0],
        
        # Flu (fever, cough, fatigue, body ache, headache)
        [1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
        [1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
        [1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1],
        
        # COVID-19 (fever, cough, loss of taste, shortness of breath, fatigue)
        [1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0],
        [1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
        [1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0],
        
        # Bronchitis (cough, chest pain, shortness of breath, fatigue)
        [0, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0],
        [1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0],
        
        # Pneumonia (fever, cough, chest pain, shortness of breath, fatigue, body ache)
        [1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0],
        [1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0],
        [1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0],
        
        # Strep Throat (fever, sore throat, headache, fatigue)
        [1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        
        # Allergies (runny nose, sneezing, no fever usually)
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0],
        [0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0],
        
        # Chickenpox (fever, rash, fatigue, headache)
        [1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0],
        [1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0],
        [1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0],
    ]
    labels = [
        0, 0, 0,  # Cold
        1, 1, 1,  # Flu
        2, 2, 2,  # COVID
        3, 3, 3,  # Bronchitis
        4, 4, 4,  # Pneumonia
        5, 5, 5,  # Strep Throat
        6, 6, 6,  # Allergies
        7, 7, 7,  # Chickenpox
    ]
    return features, labels

symptom_names = [
    "Fever", "Cough", "Sore Throat", "Fatigue", "Headache", "Body Ache", "Loss of Taste", "Shortness of Breath",
    "Chest Pain", "Runny Nose", "Sneezing", "Rash", "Diarrhea", "Nausea"
]

disease_names = [
    "Cold", "Flu", "COVID-19", "Bronchitis", "Pneumonia", "Strep Throat", "Allergies", "Chickenpox"
]