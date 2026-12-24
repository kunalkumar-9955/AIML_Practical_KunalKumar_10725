"""
Practical 18: Rule-based car fault diagnosis expert system.
The program asks symptom questions and applies IF-THEN rules.
Run: python Practical_18_Fault_Diagnosis_Expert_System.py
"""

def ask(question):
    """Read a yes/no answer safely."""
    while True:
        answer = input(question + " (yes/no): ").strip().lower()
        if answer in {"yes", "y"}:
            return True
        if answer in {"no", "n"}:
            return False
        print("Please enter yes or no.")


def diagnose():
    battery_click = ask("Do you hear clicking when starting?")
    lights_dim = ask("Are dashboard/headlights dim?")
    engine_cranks = ask("Does the engine crank?")
    fuel_smell = ask("Can you smell fuel?")
    overheating = ask("Is the engine overheating?")

    # IF-THEN production rules.
    if battery_click and lights_dim:
        return "Possible weak battery or loose battery connection."
    if not engine_cranks and not battery_click:
        return "Possible starter motor or ignition circuit issue."
    if engine_cranks and fuel_smell:
        return "Possible ignition/spark problem. Get it inspected."
    if overheating:
        return "Possible cooling-system issue. Stop safely and seek assistance."
    if engine_cranks:
        return "No exact rule matched; fuel delivery or sensor issue may be involved."
    return "Insufficient symptoms. Consult a qualified mechanic."


if __name__ == "__main__":
    print("Car Fault Diagnosis (educational demonstration)")
    print(diagnose())
