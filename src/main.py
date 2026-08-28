from pathlib import Path
import json
import pandas as pd

from parser import extract_resume_text
from scorer import (
    calculate_similarity,
    calculate_skill_match,
    calculate_final_score
)
from agent import generate_reasoning


# -----------------------------
# 1. Load Job Description
# -----------------------------

with open("data/job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()


# -----------------------------
# 2. Required Skills
# -----------------------------

required_skills = [
    "Python",
    "SQL",
    "Pandas",
    "Excel",
    "Power BI",
    "Data Analysis",
    "Basic Statistics"
]


# -----------------------------
# 3. Find all resumes
# -----------------------------

resume_folder = Path("data/resumes")

resume_files = [
    file for file in resume_folder.iterdir()
    if file.suffix.lower() in [".pdf", ".docx", ".txt"]
]


# -----------------------------
# 4. Screen each resume
# -----------------------------

results = []

for resume_file in resume_files:

    print(f"\nProcessing: {resume_file.name}")

    # Read resume
    resume_text = extract_resume_text(resume_file)

    # NLP similarity
    similarity_score = calculate_similarity(
        job_description,
        resume_text
    )

    # Skill matching
    skill_score, matched_skills, missing_skills = calculate_skill_match(
        required_skills,
        resume_text
    )

    # Final score
    final_score = calculate_final_score(
        similarity_score,
        skill_score
    )

    # AI reasoning
    print("Generating AI reasoning...")

    reasoning = generate_reasoning(
        resume_file.stem,
        job_description,
        matched_skills,
        missing_skills,
        final_score
    )

    # Recommendation
    if final_score >= 60:
        recommendation = "Shortlist"
    else:
        recommendation = "Do Not Shortlist"

    # Store result
    results.append({
        "Candidate": resume_file.stem,
        "NLP Similarity": similarity_score,
        "Skill Match": skill_score,
        "Final Score": final_score,
        "Recommendation": recommendation,
        "Matched Skills": matched_skills,
        "Missing Skills": missing_skills,
        "AI Reasoning": reasoning
    })


# -----------------------------
# 5. Create DataFrame
# -----------------------------

results_df = pd.DataFrame(results)


# -----------------------------
# 6. Rank candidates
# -----------------------------

if not results_df.empty:

    results_df = results_df.sort_values(
        by="Final Score",
        ascending=False
    )

    results_df.insert(
        0,
        "Rank",
        range(1, len(results_df) + 1)
    )


# -----------------------------
# 7. Create output folder
# -----------------------------

output_folder = Path("output")
output_folder.mkdir(exist_ok=True)


# -----------------------------
# 8. Save CSV
# -----------------------------

csv_file = output_folder / "ranked_candidates.csv"

csv_df = results_df.copy()

csv_df["Matched Skills"] = csv_df["Matched Skills"].apply(
    lambda skills: ", ".join(skills)
)

csv_df["Missing Skills"] = csv_df["Missing Skills"].apply(
    lambda skills: ", ".join(skills)
)

csv_df.to_csv(
    csv_file,
    index=False
)


# -----------------------------
# 9. Save JSON
# -----------------------------

json_file = output_folder / "ranked_candidates.json"

with open(json_file, "w", encoding="utf-8") as file:
    json.dump(
        results_df.to_dict(orient="records"),
        file,
        indent=4
    )


# -----------------------------
# 10. Display results
# -----------------------------

print("\n")
print("=" * 70)
print("RESUME SCREENING RESULTS")
print("=" * 70)

if not results_df.empty:

    print(
        csv_df[
            [
                "Rank",
                "Candidate",
                "NLP Similarity",
                "Skill Match",
                "Final Score",
                "Recommendation"
            ]
        ].to_string(index=False)
    )

else:

    print("No resumes found.")


print("\nCSV saved to:")
print(csv_file)

print("\nJSON saved to:")
print(json_file)