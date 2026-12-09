from pydantic import BaseModel, field_validator


class ParsedProfile(BaseModel):
    name: str
    skills: list[str]
    experience_years: int
    email: str
    salary: int

    @field_validator("experience_years")
    @classmethod
    def validate_experience_years(cls, value):
        if value < 5:
            raise ValueError("Experience years must be at least 5.")
        return value

    @field_validator("skills")
    @classmethod
    def validate_skills(cls, value):
        if len(value) < 3:
            raise ValueError("Skills must contain at least 3 skills.")
        return value

    @field_validator("salary")
    @classmethod
    def validate_salary(cls, value):
        if value < 50000:
            raise ValueError("Salary must be at least 50000.")
        return value

