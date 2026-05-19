from data import Symptom

class ExpertSystem:
    def recommend(self, symptoms):
        rec = "Recommendations: "
        
        # COVID-19 indicators
        if symptoms[Symptom.FEVER.value] and symptoms[Symptom.COUGH.value] and symptoms[Symptom.LOSS_OF_TASTE.value]:
            rec += "Possible COVID-19. Isolate, test, seek medical help. "
        
        # Pneumonia indicators (severe)
        elif symptoms[Symptom.FEVER.value] and symptoms[Symptom.COUGH.value] and symptoms[Symptom.CHEST_PAIN.value] and symptoms[Symptom.SHORTNESS_OF_BREATH.value]:
            rec += "Possible Pneumonia. SEEK IMMEDIATE MEDICAL ATTENTION. "
        
        # Bronchitis indicators
        elif symptoms[Symptom.COUGH.value] and symptoms[Symptom.CHEST_PAIN.value] and symptoms[Symptom.SHORTNESS_OF_BREATH.value]:
            rec += "Possible Bronchitis. Rest, hydrate, avoid irritants. Consult doctor if symptoms persist. "
        
        # Strep Throat indicators
        elif symptoms[Symptom.FEVER.value] and symptoms[Symptom.SORE_THROAT.value] and not symptoms[Symptom.COUGH.value]:
            rec += "Possible Strep Throat. Get tested, may need antibiotics. See a doctor. "
        
        # Chickenpox indicators (rash with fever)
        elif symptoms[Symptom.FEVER.value] and symptoms[Symptom.RASH.value]:
            rec += "Possible Chickenpox. Isolate, avoid scratching. Consult a doctor immediately. "
        
        # Flu indicators
        elif symptoms[Symptom.FEVER.value] and symptoms[Symptom.COUGH.value] and symptoms[Symptom.BODY_ACHE.value]:
            rec += "Likely Flu. Rest, hydrate, consider antiviral treatment. See a doctor. "
        
        # Allergies indicators
        elif symptoms[Symptom.RUNNY_NOSE.value] and symptoms[Symptom.SNEEZING.value] and not symptoms[Symptom.FEVER.value]:
            rec += "Likely Allergies. Use antihistamines, avoid allergens. "
        
        # Cold indicators
        elif symptoms[Symptom.COUGH.value] and symptoms[Symptom.SORE_THROAT.value] and not symptoms[Symptom.FEVER.value]:
            rec += "Likely Cold. Rest, drink fluids, use decongestants. "
        
        else:
            rec += "Monitor symptoms. Consult a doctor if they worsen or persist. "
        
        return rec