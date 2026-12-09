# smart-resume-parser
A Python CLI tool that extracts structured data (name, skills, experience, salary, email) from raw resume paragraphs and validates it into clean JSON using Pydantic.
# Smart Resume & Job Description Parser

A Python CLI tool that extracts key candidate information (name, skills, experience years, salary, and email) from unstructured raw text paragraphs and validates it into a clean, structured JSON format using Pydantic v2.

## Features

- Text Extraction (extractor.py): Uses Regular Expressions (re) to parse unstructured resume or job description paragraphs into structured fields.
- Strict Data Validation (model.py): Leverages Pydantic BaseModel and @field_validator to enforce business rules:
  - Minimum 5 years of experience required.
  - Minimum 3 skills required in the skills list.
  - Minimum expected salary of 50,000.
- Clean Error Handling (main.py): Catches ValidationError exceptions and displays clear, human-readable validation feedback without crashing.

## Project Structure

```text
smart_parser/
│
├── model.py           # Pydantic data schemas and custom field validators
├── extractor.py       # Regex-based text extraction logic
├── main.py            # CLI entry point and validation error handling
└── README.md          # Project documentation
```

## Setup & Installation

1. Clone the repository:
   ```bash
   git clone https://github.com<your-username>/smart-resume-parser.git
   cd smart-resume-parser
   ```

2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install pydantic
   ```

## Usage

Run the main script from your terminal:

```bash
python main.py
```

When prompted, paste a resume paragraph in a single line and press Enter:

```text
Name: Usman Tariq. Skills: Python, FastAPI, PostgreSQL, Docker. Experience: 6. Salary: 250000. Email: usman.tariq@example.com
```

### Sample Output (Valid Input)

```json
{
    "name": "Usman Tariq",
    "skills": [
        "Python",
        "FastAPI",
        "PostgreSQL",
        "Docker"
    ],
    "experience_years": 6,
    "email": "usman.tariq@example.com",
    "salary": 250000
}
```
