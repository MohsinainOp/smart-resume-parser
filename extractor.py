import re


def _first_match(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else ""


def parse_resume(user_data):
    name = _first_match(r"Name:\s*(.+)", user_data)
    skills_text = _first_match(r"Skills:\s*(.+)", user_data)
    skills = [skill.strip() for skill in skills_text.split(",") if skill.strip()]
    experience_text = _first_match(r"Experience:\s*(\d+)", user_data)
    salary_text = _first_match(r"Salary:\s*(\d+)", user_data)
    email = _first_match(r"Emails?:\s*(\S+)", user_data)

    return {
        "name": name,
        "skills": skills,
        "experience_years": int(experience_text) if experience_text else 0,
        "salary": int(salary_text) if salary_text else 0,
        "email": email,
    }
