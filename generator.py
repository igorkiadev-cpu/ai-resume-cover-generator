def generate_cover_letter(job_description, resume_text):
    cover_letter = f"""
Dear Hiring Manager,

I am writing to express my interest in the position described below.

Job Description Summary:
{job_description}

Based on my resume, I believe I am a strong fit for this role. My background includes relevant technical skills, problem-solving ability, and a strong motivation to deliver high-quality results.

Resume Highlights:
{resume_text}

I am confident I can contribute positively to your project or team and would love the opportunity to discuss this further.

Best regards,
AI Resume Generator
"""
    return cover_letter


if __name__ == "__main__":
    print("=== AI Resume & Cover Letter Generator ===\n")

    job_description = input("Paste the job description:\n\n")
    print("\n----------------------------\n")
    resume_text = input("Paste your resume text:\n\n")

    result = generate_cover_letter(job_description, resume_text)

    print("\n=== GENERATED COVER LETTER ===\n")
    print(result)
