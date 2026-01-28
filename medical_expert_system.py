import tkinter as tk

# ================== EXPERT SYSTEM ==================
def diagnose(symptoms):
    # Full rules are kept
    diagnoses = []

    # ---------------- Common Cold ----------------
    if symptoms.get('fever') == 'low' and symptoms.get('sore_throat') == 'yes' and symptoms.get('cough') == 'yes':
        diagnoses.append('Common Cold')
    if symptoms.get('fatigue') == 'yes' and symptoms.get('sore_throat') == 'yes' and symptoms.get('fever') == 'none':
        diagnoses.append('Common Cold')
    if symptoms.get('headache') == 'mild' and symptoms.get('cough') == 'yes' and symptoms.get('fever') == 'low':
        diagnoses.append('Common Cold')
    if symptoms.get('runny_nose') == 'yes' and symptoms.get('sore_throat') == 'yes':
        diagnoses.append('Common Cold')

    # ---------------- Influenza ----------------
    if symptoms.get('fever') == 'high' and symptoms.get('body_ache') == 'yes' and symptoms.get('fatigue') == 'yes':
        diagnoses.append('Influenza')
    if symptoms.get('fever') == 'high' and symptoms.get('headache') == 'severe' and symptoms.get('duration_days', 0) >= 3:
        diagnoses.append('Influenza')
    if symptoms.get('fever') == 'high' and symptoms.get('cough') == 'yes' and symptoms.get('body_ache') == 'yes':
        diagnoses.append('Influenza')
    if symptoms.get('fatigue') == 'yes' and symptoms.get('fever') == 'high' and symptoms.get('sore_throat') == 'yes':
        diagnoses.append('Influenza')
    if symptoms.get('fever') == 'high' and symptoms.get('chills') == 'yes':
        diagnoses.append('Influenza')

    # ---------------- Migraine ----------------
    if symptoms.get('headache') == 'severe' and symptoms.get('nausea') == 'yes' and symptoms.get('fever') == 'none':
        diagnoses.append('Migraine')
    if symptoms.get('headache') == 'severe' and symptoms.get('vomiting') == 'yes' and symptoms.get('fever') == 'none':
        diagnoses.append('Migraine')
    if symptoms.get('headache') == 'severe' and symptoms.get('light_sensitivity') == 'yes':
        diagnoses.append('Migraine')
    if symptoms.get('headache') == 'severe' and symptoms.get('fatigue') == 'yes' and symptoms.get('fever') == 'none':
        diagnoses.append('Migraine')

    # ---------------- Food Poisoning ----------------
    if symptoms.get('vomiting') == 'yes' and symptoms.get('diarrhea') == 'yes' and symptoms.get('fever') != 'high':
        diagnoses.append('Food Poisoning')
    if symptoms.get('nausea') == 'yes' and symptoms.get('diarrhea') == 'yes' and symptoms.get('duration_days', 0) <= 2:
        diagnoses.append('Food Poisoning')
    if symptoms.get('stomach_pain') == 'yes' and symptoms.get('vomiting') == 'yes':
        diagnoses.append('Food Poisoning')
    if symptoms.get('diarrhea') == 'yes' and symptoms.get('dehydration_signs') == 'yes':
        diagnoses.append('Food Poisoning')

    # ---------------- Dehydration ----------------
    if symptoms.get('dehydration_signs') == 'yes' and symptoms.get('vomiting') == 'yes' and symptoms.get('diarrhea') == 'yes':
        diagnoses.append('Dehydration')
    if symptoms.get('dehydration_signs') == 'yes' and symptoms.get('fatigue') == 'yes':
        diagnoses.append('Dehydration')

    # ---------------- Acute Cough ----------------
    if symptoms.get('cough') == 'yes' and symptoms.get('fever') == 'none':
        diagnoses.append('Acute Cough')

    # ---------------- Throat Infection ----------------
    if symptoms.get('sore_throat') == 'yes' and symptoms.get('fever') == 'high' and symptoms.get('cough') == 'no':
        diagnoses.append('Throat Infection')
    if symptoms.get('sore_throat') == 'yes' and symptoms.get('difficulty_swallowing') == 'yes':
        diagnoses.append('Throat Infection')
    if symptoms.get('sore_throat') == 'yes' and symptoms.get('swollen_glands') == 'yes':
        diagnoses.append('Throat Infection')

    return list(set(diagnoses))


# ================== GUI ==================
root = tk.Tk()
root.title("Medical Diagnosis Expert System")
root.geometry("550x520")

# Symptoms list
symptom_list = [
    'fever', 'high fever', 'cough', 'sore throat', 'headache', 'vomiting', 
    'diarrhea', 'body ache', 'fatigue', 'runny nose', 'light sensitivity', 
    'stomach pain', 'dehydration', 'difficulty swallowing', 'swollen glands', 'chills'
]

# Map GUI labels to internal keys
symptom_key_map = {
    'fever': ('fever', 'low'),
    'high fever': ('fever', 'high'),
    'cough': ('cough', 'yes'),
    'sore throat': ('sore_throat', 'yes'),
    'headache': ('headache', 'severe'),
    'vomiting': ('vomiting', 'yes'),
    'diarrhea': ('diarrhea', 'yes'),
    'body ache': ('body_ache', 'yes'),
    'fatigue': ('fatigue', 'yes'),
    'runny nose': ('runny_nose', 'yes'),
    'light sensitivity': ('light_sensitivity', 'yes'),
    'stomach pain': ('stomach_pain', 'yes'),
    'dehydration': ('dehydration_signs', 'yes'),
    'difficulty swallowing': ('difficulty_swallowing', 'yes'),
    'swollen glands': ('swollen_glands', 'yes'),
    'chills': ('chills', 'yes')
}

# Create checkboxes
checkbox_vars = {}
tk.Label(root, text="Select your symptoms:", font=("Arial", 12)).pack(pady=10)
frame = tk.Frame(root)
frame.pack()
for i, symptom in enumerate(symptom_list):
    var = tk.IntVar()
    checkbox = tk.Checkbutton(frame, text=symptom, variable=var)
    checkbox.grid(row=i // 3, column=i % 3, sticky='w', padx=10, pady=5)
    checkbox_vars[symptom] = var

# Result label
result_label = tk.Label(root, text="", font=("Arial", 11), wraplength=500, justify="center")
result_label.pack(pady=15)


# Button callback
def run_diagnosis():
    # Initialize all symptoms to default
    symptoms = {v: 'no' for v in [
        'fever', 'cough', 'runny_nose', 'sore_throat', 'headache', 'vomiting', 'diarrhea',
        'body_ache', 'fatigue', 'light_sensitivity', 'stomach_pain', 'dehydration_signs',
        'difficulty_swallowing', 'swollen_glands', 'chills'
    ]}
    symptoms['fever'] = 'none'
    symptoms['headache'] = 'none'
    symptoms['duration_days'] = 1

    recognised = False
    for symptom, var in checkbox_vars.items():
        if var.get() == 1:
            recognised = True
            key, value = symptom_key_map[symptom]
            symptoms[key] = value

    if not recognised:
        result_label.config(text="No symptoms selected.\nPlease consult a doctor.")
        return

    # Diagnose strictly with rules
    diagnosis = diagnose(symptoms)

    # If no strict diagnosis, suggest possible diseases based on any selected symptom
    if diagnosis:
        result_label.config(text="Possible diagnosis:\n" + ", ".join(diagnosis) +
                                   "\n\nPlease consult a doctor for confirmation.")
    else:
        # Partial match
        possible = []
        disease_symptoms = {
            'Common Cold': {'fever', 'cough', 'sore_throat', 'runny_nose', 'fatigue', 'headache'},
            'Influenza': {'fever', 'cough', 'fatigue', 'body_ache', 'chills', 'headache'},
            'Migraine': {'headache', 'nausea', 'vomiting', 'light_sensitivity', 'fatigue'},
            'Food Poisoning': {'nausea', 'vomiting', 'diarrhea', 'stomach_pain'},
            'Dehydration': {'fatigue', 'vomiting', 'diarrhea', 'dehydration_signs'},
            'Acute Cough': {'cough'},
            'Throat Infection': {'sore_throat', 'difficulty_swallowing', 'swollen_glands', 'fever'}
        }
        selected_keys = {key for key, value in symptoms.items() if value != 'no' and key != 'duration_days'}
        for disease, sym_set in disease_symptoms.items():
            if selected_keys & sym_set:
                possible.append(disease)

        if possible:
            result_label.config(text="You might have one of the following conditions:\n" +
                                       ", ".join(possible) +
                                       "\nPlease consult a doctor for confirmation.")
        else:
            result_label.config(text="No clear diagnosis.\nPlease consult a doctor.")


# Diagnose button
tk.Button(root, text="Diagnose", command=run_diagnosis, width=20, bg="lightblue").pack(pady=10)

root.mainloop()