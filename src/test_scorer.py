from parser import extract_resume_text
from scorer import (
    calculate_similarity,
    calculate_skill_match,
    calculate_final_score
)


# Read the Job Description
with open("data/job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()


# Read the resume
resume_text = extract_resume_text("data/resumes/test_resume.txt")


# Required skills from our Job Description
required_skills = [
    "Python",
    "SQL",
    "Pandas",
    "Excel",
    "Power BI",
    "Data Analysis",
    "Basic Statistics"
]


# Calculate scores
similarity_score = calculate_similarity(
    job_description,
    resume_text
)

skill_score, matched_skills, missing_skills = calculate_skill_match(
    required_skills,
    resume_text
)

final_score = calculate_final_score(
    similarity_score,
    skill_score
)


# Display results
print("\n===== RESUME SCREENING RESULT =====")

print(f"\nNLP Similarity Score: {similarity_score}%")
print(f"Skill Match Score: {skill_score}%")
print(f"Final Score: {final_score}%")

print("\nMatched Skills:")
for skill in matched_skills:
    print(f"  ✓ {skill}")

print("\nMissing Skills:")
for skill in missing_skills:
    print(f"  ✗ {skill}")