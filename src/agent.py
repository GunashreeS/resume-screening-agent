import requests


def generate_reasoning(
    candidate_name,
    job_description,
    matched_skills,
    missing_skills,
    final_score
):
    prompt = f"""
You are a professional resume screening assistant.

Evaluate the candidate against the provided job description.

Job Description:
{job_description}

Candidate:
{candidate_name}

Matched Skills:
{", ".join(matched_skills)}

Missing Skills:
{", ".join(missing_skills)}

Final Score:
{final_score}%

Give a concise explanation containing:
1. Why the candidate is a good or weak match.
2. Important strengths.
3. Important skill gaps.
4. Final recommendation: Shortlist or Do Not Shortlist.

Do not invent information.
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:3b",
            "prompt": prompt,
            "stream": False
        }
    )

    response.raise_for_status()

    return response.json()["response"]