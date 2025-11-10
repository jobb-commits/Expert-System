# Simple medical diagnosis expert system 

def ask_yes_no(prompt):
    while True:
        ans = input(f"{prompt} (yes/no): ").strip().lower()
        if ans in ['yes', 'no']:
            return ans == 'yes'
        print("Please enter yes or no.")

def collect_symptoms():
    print("-.- SYMPTOM CHECKER")
    facts = {}
    facts['fever'] = ask_yes_no("Do you have a fever?")
    facts['headache'] = ask_yes_no("Do you have a headache?")
    facts['sore_throat'] = ask_yes_no("Do you have a sore throat?")
    facts['cough'] = ask_yes_no("Do you have a cough?")
    facts['fatigue'] = ask_yes_no("Do you feel fatigued or weak?")
    facts['body_pain'] = ask_yes_no("Do you have muscle or body pain?")
    facts['runny_nose'] = ask_yes_no("Do you have a runny or stuffy nose?")
    facts['loss_taste_smell'] = ask_yes_no("Have you lost your sense of taste or smell?")
    facts['nausea'] = ask_yes_no("Do you feel nausea or vomiting?")
    facts['chills'] = ask_yes_no("Do you have chills or shivering?")
    facts['abdominal_pain'] = ask_yes_no("Do you have abdominal pain?")
    return facts

# Rules section

def rule_malaria(facts, conclusions, trace):
    if facts['fever'] and facts['headache'] and facts['chills'] and facts['fatigue']:
        conclusions['diagnosis'] = 'Malaria'
        conclusions['advice'] = 'Get tested for malaria and seek immediate medical treatment'
        trace.append("Rule R1: fever + headache + chills + fatigue → Malaria")

def rule_typhoid(facts, conclusions, trace):
    if facts['fever'] and facts['headache'] and facts['nausea'] and facts['fatigue'] and facts['abdominal_pain']:
        conclusions['diagnosis'] = 'Typhoid'
        conclusions['advice'] = 'Consult a doctor for a Widal test and antibiotics.'
        trace.append("Rule R2: fever + headache + nausea + fatigue + abdominal pain → Typhoid")

def rule_flu(facts, conclusions, trace):
    if facts['fever'] and facts['cough'] and facts['sore_throat'] and facts['fatigue'] and facts['body_pain']:
        conclusions['diagnosis'] = 'Influenza (Flu)'
        conclusions['advice'] = 'Rest, stay hydrated, and consider visiting a clinic.'
        trace.append("Rule R3: fever + cough + sore throat + fatigue + body pain → Flu")

def rule_common_cold(facts, conclusions, trace):
    if facts['fever'] and facts['cough'] and facts['sore_throat'] and facts['runny_nose']:
        conclusions['diagnosis'] = 'Common Cold'
        conclusions['advice'] = 'Drink plenty of fluids, rest, and take over-the-counter cold medicine.'
        trace.append("Rule R4: fever + cough + sore throat + runny nose → Common Cold")

def rule_covid(facts, conclusions, trace):
    if facts['fever'] and facts['cough'] and facts['fatigue'] and facts['loss_taste_smell']:
        conclusions['diagnosis'] = 'COVID-19'
        conclusions['advice'] = 'Isolate and take a COVID-19 test. Seek medical help if symptoms worsen.'
        trace.append("Rule R5: fever + cough + fatigue + loss of taste/smell → COVID-19")

RULES = [
    rule_malaria,
    rule_typhoid,
    rule_flu,
    rule_common_cold,
    rule_covid
]

def forward_chain(facts):
    conclusions = {}
    trace = []
    changed = True
    while changed:
        changed = False
        before = conclusions.copy()
        for rule in RULES:
            rule(facts, conclusions, trace)
        if conclusions != before:
            changed = True
    return conclusions, trace

def explain(conclusions, trace):
    print("\n -.- EXPLANATION")
    if trace:
        for i, t in enumerate(trace, start=1):
            print(f"{i}. {t}")
    else:
        print("No diagnosis rules fired.")
    print("\n -.- FINAL DIAGNOSIS")
    if 'diagnosis' in conclusions:
        print(f"Diagnosis: {conclusions['diagnosis']}")
        print(f"Advice: {conclusions['advice']}")
    else:
        print("Diagnosis: Unable to determine. Please consult a doctor.")

def main():
    facts = collect_symptoms()
    conclusions, trace = forward_chain(facts)
    explain(conclusions, trace)

if __name__ == "__main__":
    main()
