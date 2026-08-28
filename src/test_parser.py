from parser import extract_resume_text

resume_path = "data/resumes/test_resume.txt"

text = extract_resume_text(resume_path)

print("----- RESUME TEXT -----")
print(text)