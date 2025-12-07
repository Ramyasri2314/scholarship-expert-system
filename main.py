# Scholarship Eligibility & Recommendation Expert System
# Author: Mucha Ramya Sri

from typing import Dict, List

# ---------- 1. Knowledge Base: Scholarships and Rules ---------- #

scholarships = [
    {
        "name": "Global Merit Scholarship",
        "description": "For high academic performers with CGPA >= 8.0.",
        "rules": [
            {
                "condition": lambda s: s["cgpa"] >= 8.5,
                "text": "CGPA is at least 8.5 (strong merit).",
                "weight": 3
            },
            {
                "condition": lambda s: 8.0 <= s["cgpa"] < 8.5,
                "text": "CGPA is between 8.0 and 8.49 (good merit).",
                "weight": 2
            },
            {
                "condition": lambda s: not s["has_other_scholarship"],
                "text": "Student does not already receive another major scholarship.",
                "weight": 1
            }
        ],
        "min_score_for_eligibility": 3
    },
    {
        "name": "Need-Based Support Scholarship",
        "description": "For students from low-income families.",
        "rules": [
            {
                "condition": lambda s: s["family_income"] < 300000,
                "text": "Family income is below 3 Lakhs / year (high financial need).",
                "weight": 3
            },
            {
                "condition": lambda s: s["family_income"] < 500000,
                "text": "Family income is below 5 Lakhs / year (medium financial need).",
                "weight": 2
            },
            {
                "condition": lambda s: s["cgpa"] >= 6.5,
                "text": "CGPA is at least 6.5 to maintain academic progress.",
                "weight": 1
            }
        ],
        "min_score_for_eligibility": 3
    },
    {
        "name": "International Student Mobility Scholarship",
        "description": "For students studying outside their home country.",
        "rules": [
            {
                "condition": lambda s: s["is_international_student"],
                "text": "Student is enrolled as an international student.",
                "weight": 3
            },
            {
                "condition": lambda s: s["cgpa"] >= 7.5,
                "text": "CGPA is at least 7.5.",
                "weight": 2
            },
            {
                "condition": lambda s: s["current_level"] in ["Masters", "PhD"],
                "text": "Student is pursuing Masters or PhD.",
                "weight": 1
            }
        ],
        "min_score_for_eligibility": 4
    },
    {
        "name": "Women in STEM Scholarship",
        "description": "For female students in STEM fields (CS, ECE, Data Science, etc.).",
        "rules": [
            {
                "condition": lambda s: s["gender"].lower() == "female",
                "text": "Student identifies as female.",
                "weight": 3
            },
            {
                "condition": lambda s: any(
                    kw in s["field_of_study"].lower()
                    for kw in ["data", "science", "computer", "cs", "ece", "engineering", "it", "ai"]
                ),
                "text": "Field of study is in STEM (e.g., CS, ECE, Data Science).",
                "weight": 2
            },
            {
                "condition": lambda s: s["cgpa"] >= 7.0,
                "text": "CGPA is at least 7.0.",
                "weight": 1
            }
        ],
        "min_score_for_eligibility": 4
    }
]

# ---------- 2. Inference Engine ---------- #

def evaluate_scholarship(student: Dict, scholarship: Dict) -> Dict:
    score = 0
    max_score = sum(rule["weight"] for rule in scholarship["rules"])
    satisfied_rules = []
    failed_rules = []

    for rule in scholarship["rules"]:
        if rule["condition"](student):
            score += rule["weight"]
            satisfied_rules.append(rule["text"])
        else:
            failed_rules.append(rule["text"])

    return {
        "score": score,
        "max_score": max_score,
        "satisfied_rules": satisfied_rules,
        "failed_rules": failed_rules
    }


def classify_eligibility(score: int, min_score: int, max_score: int) -> str:
    if score >= max_score:
        return "Highly Eligible"
    elif score >= min_score:
        return "Eligible"
    elif score > 0:
        return "Low Eligibility"
    else:
        return "Not Eligible"


def run_expert_system(student: Dict) -> List[Dict]:
    results = []
    for sch in scholarships:
        eval_result = evaluate_scholarship(student, sch)
        label = classify_eligibility(
            eval_result["score"],
            sch["min_score_for_eligibility"],
            eval_result["max_score"]
        )
        results.append({
            "name": sch["name"],
            "description": sch["description"],
            "score": eval_result["score"],
            "max_score": eval_result["max_score"],
            "label": label,
            "satisfied_rules": eval_result["satisfied_rules"],
            "failed_rules": eval_result["failed_rules"]
        })
    return results

# ---------- 3. Text Interface ---------- #

def get_student_profile_from_user() -> Dict:
    print("=== Scholarship Eligibility & Recommendation Expert System ===\n")

    name = input("Student name: ")

    cgpa = float(input("CGPA (0-10): "))
    income = int(input("Annual family income (in INR, e.g., 450000): "))

    intl = input("Are you an international student? (yes/no): ").strip().lower() == "yes"
    field = input("Field of study (e.g., Data Science, ECE, CS, Business): ").strip()

    gender = input("Gender (female/male/other): ").strip()
    level = input("Current level (Bachelors/Masters/PhD): ").strip().title()

    other_sch = input("Do you already receive another major scholarship? (yes/no): ").strip().lower() == "yes"

    student = {
        "name": name,
        "cgpa": cgpa,
        "family_income": income,
        "is_international_student": intl,
        "field_of_study": field,
        "gender": gender,
        "current_level": level,
        "has_other_scholarship": other_sch
    }
    return student


def print_results(student: Dict, results: List[Dict]):
    print("\n\n===== RECOMMENDATIONS FOR:", student["name"], "=====\n")

    any_eligible = False
    for res in results:
        print(f"Scholarship: {res['name']}")
        print(f"  Description: {res['description']}")
        print(f"  Eligibility: {res['label']} (score {res['score']} / {res['max_score']})")

        if res["satisfied_rules"]:
            print("  Reasons in favor:")
            for r in res["satisfied_rules"]:
                print("   ✓", r)
        if res["failed_rules"]:
            print("  Conditions not satisfied:")
            for r in res["failed_rules"]:
                print("   ✗", r)
        print("-" * 60)

        if res["label"] in ["Highly Eligible", "Eligible"]:
            any_eligible = True

    if not any_eligible:
        print("No strong scholarship matches found. Try checking university- or country-specific options.\n")


def main():
    student = get_student_profile_from_user()
    results = run_expert_system(student)
    print_results(student, results)


if __name__ == "__main__":
    main()
