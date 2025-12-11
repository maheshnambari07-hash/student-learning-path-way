#!/usr/bin/env python3
"""
Student Learning Pathway Generator
---------------------------------
This Python script creates a personalized learning pathway for students
based on their grade level, interests, and skill level.

Features:
- CLI input
- Predefined curriculum for grades 1–12
- Personalized learning recommendations
- Optional export to JSON

Run: python3 student_learning_path.py
"""

import json
from datetime import datetime

# ---------------------------------------------
# Sample curriculum database
# ---------------------------------------------
CURRICULUM = {
    "math": [
        "Basic Arithmetic", "Fractions & Decimals", "Algebra", "Geometry", "Trigonometry",
        "Calculus", "Statistics", "Probability"
    ],
    "science": [
        "General Science", "Biology", "Chemistry", "Physics", "Environmental Science"
    ],
    "coding": [
        "Basic Computer Usage", "Block Programming", "Python Basics", "Data Structures",
        "Algorithms", "Web Development", "Machine Learning"
    ],
    "english": [
        "Reading Skills", "Grammar Basics", "Creative Writing", "Essay Writing", "Literature Analysis"
    ]
}

# ---------------------------------------------
# Helper functions
# ---------------------------------------------

def ask(prompt, valid=None, cast=str):
    while True:
        val = input(prompt).strip()
        if cast != str:
            try:
                val = cast(val)
            except:
                print("Invalid input. Try again.")
                continue
        if valid and val not in valid:
            print("Invalid choice. Try again.")
        else:
            return val


def generate_pathway(grade, interests, skill):
    pathway = {}

    for subject in interests:
        topics = CURRICULUM.get(subject, [])
        # Determine difficulty window
        if skill == "beginner":
            pathway[subject] = topics[:2]
        elif skill == "intermediate":
            pathway[subject] = topics[1:4]
        else:  # advanced
            pathway[subject] = topics[3:]

    return pathway


def export_json(data, filename=None):
    if filename is None:
        filename = f"learning_path_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Learning pathway exported to {filename}")


# ---------------------------------------------
# Main Program
# ---------------------------------------------

def main():
    print("\n=== STUDENT LEARNING PATHWAY GENERATOR ===\n")

    grade = ask("Enter grade level (1–12): ", cast=int)

    print("\nAvailable subjects: math, science, coding, english")
    interests = input("Enter interests (comma-separated): ").lower().split(',')
    interests = [x.strip() for x in interests if x.strip() in CURRICULUM]

    if not interests:
        print("No valid subjects selected. Exiting.")
        return

    skill = ask(
        "Skill level (beginner / intermediate / advanced): ",
        valid=["beginner", "intermediate", "advanced"]
    )

    pathway = generate_pathway(grade, interests, skill)

    print("\n=== YOUR PERSONALIZED LEARNING PATHWAY ===")
    print(f"Grade Level: {grade}")
    print(f"Skill Level: {skill.capitalize()}")
    print(f"Subjects Selected: {', '.join(interests)}")

    for subject, topics in pathway.items():
        print(f"\n➡ {subject.upper()}")
        for t in topics:
            print("   -", t)

    save = ask("\nSave pathway to JSON? (y/n): ", valid=["y", "n"])
    if save == "y":
        export_json({
            "grade": grade,
            "skill": skill,
            "interests": interests,
            "pathway": pathway
        })

    print("\nDone!")


if __name__ == "__main__":
    main()
