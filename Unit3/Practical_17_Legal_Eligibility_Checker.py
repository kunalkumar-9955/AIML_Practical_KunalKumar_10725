"""
Practical 17: Rule-based legal eligibility checker.
Demonstrates example age rules for voting, driving and employment.
Actual legal requirements vary by jurisdiction; these are illustrative rules.
Run: python Practical_17_Legal_Eligibility_Checker.py
"""

def check_eligibility(age):
    """Return eligibility using the example thresholds defined below."""
    return {
        "Voting (example threshold 18)": age >= 18,
        "Driving (example threshold 18)": age >= 18,
        "Adult employment (example threshold 18)": age >= 18,
    }


if __name__ == "__main__":
    age = int(input("Enter age in years: "))
    if age < 0:
        print("Age cannot be negative.")
    else:
        print(f"Eligibility for age {age}:")
        for activity, eligible in check_eligibility(age).items():
            print(f"- {activity}: {'Eligible' if eligible else 'Not eligible'}")
