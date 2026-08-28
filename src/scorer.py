from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(job_description, resume_text):
    documents = [job_description, resume_text]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(similarity * 100, 2)


def calculate_skill_match(required_skills, resume_text):
    resume_lower = resume_text.lower()

    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill.lower() in resume_lower:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if required_skills:
        skill_score = (
            len(matched_skills) / len(required_skills)
        ) * 100
    else:
        skill_score = 0

    return round(skill_score, 2), matched_skills, missing_skills


def calculate_final_score(similarity_score, skill_score):
    final_score = (
        similarity_score * 0.4 +
        skill_score * 0.6
    )

    return round(final_score, 2)