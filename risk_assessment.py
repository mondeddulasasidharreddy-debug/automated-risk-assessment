"""Automated Risk Assessment: scores, classifies and ranks risks.

Score = likelihood (1-5) x impact (1-5)
Run:  python risk_assessment.py
"""

import csv

REPORT_FILE = "risk_report.csv"
FIELDS = ["name", "likelihood", "impact", "score", "level", "action"]

# (minimum score, level, recommended action), highest first
LEVELS = [
    (20, "Critical", "Act immediately and escalate to management"),
    (12, "High", "Prepare a mitigation plan this week"),
    (6, "Medium", "Assign an owner and monitor regularly"),
    (1, "Low", "Accept and review periodically"),
]


def assess(name, likelihood, impact):
    """Return one assessed risk as a dictionary."""
    score = likelihood * impact
    for minimum, level, action in LEVELS:
        if score >= minimum:
            return dict(zip(FIELDS, [name, likelihood, impact, score, level, action]))


def ask_rating(prompt):
    """Ask until the user enters a whole number from 1 to 5."""
    while True:
        value = input(prompt).strip()
        if value in {"1", "2", "3", "4", "5"}:
            return int(value)
        print("  Please enter a number from 1 to 5.")


def add_risk(risks):
    name = input("Risk description: ").strip()
    if not name:
        print("Description cannot be empty.")
        return
    likelihood = ask_rating("Likelihood (1=rare, 5=almost certain): ")
    impact = ask_rating("Impact (1=minor, 5=severe): ")
    risk = assess(name, likelihood, impact)
    risks.append(risk)
    print(f"Score {risk['score']} -> {risk['level']}: {risk['action']}")


def show_report(risks):
    if not risks:
        print("No risks added yet.")
        return
    print(f"\n{'Risk':<30}{'L':>3}{'I':>3}{'Score':>7}  Level")
    print("-" * 55)
    for r in sorted(risks, key=lambda r: r["score"], reverse=True):
        print(f"{r['name'][:29]:<30}{r['likelihood']:>3}{r['impact']:>3}"
              f"{r['score']:>7}  {r['level']}")


def save_report(risks):
    if not risks:
        print("Nothing to save.")
        return
    try:
        with open(REPORT_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(sorted(risks, key=lambda r: r["score"], reverse=True))
        print(f"Saved to {REPORT_FILE}")
    except OSError as error:
        print(f"Could not save the report: {error}")


def main():
    risks = []
    actions = {"1": add_risk, "2": show_report, "3": save_report}
    while True:
        print("\n=== Automated Risk Assessment ===")
        print("1. Add risk\n2. View report\n3. Save report (CSV)\n4. Exit")
        choice = input("Choose: ").strip()
        if choice == "4":
            break
        if choice in actions:
            actions[choice](risks)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
