"""
Practical 14: University elective course advisory system.
Recommendations are based on overlap between student interests and course skills.
Run: python Practical_14_Course_Recommendation.py
"""

COURSES = {
    "Machine Learning": {"python", "math", "data"},
    "Web Development": {"html", "css", "javascript"},
    "Data Science": {"python", "statistics", "data"},
    "Cyber Security": {"networking", "security", "linux"},
    "Cloud Computing": {"linux", "networking", "cloud"},
}


def recommend_courses(interests, top_n=3):
    """Rank courses by the number of matching interest/skill keywords."""
    interests = {item.strip().lower() for item in interests}
    scores = []
    for course, skills in COURSES.items():
        matches = interests.intersection(skills)
        scores.append((course, len(matches), sorted(matches)))

    # Highest number of matching skills comes first.
    scores.sort(key=lambda item: item[1], reverse=True)
    return [item for item in scores if item[1] > 0][:top_n]


if __name__ == "__main__":
    raw = input("Enter interests/skills separated by commas: ")
    results = recommend_courses(raw.split(","))
    if not results:
        print("No matching course found. Try Python, data, security, or cloud.")
    else:
        print("Recommended electives:")
        for course, score, matches in results:
            print(f"- {course}: {score} match(es) [{', '.join(matches)}]")
