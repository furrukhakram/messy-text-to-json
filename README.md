# Messy Text to JSON – AI Job Post Extractor

## 1. Project Overview

The **AI Job Post Extractor** is a Python-based application that uses Google's Gemini AI to convert unstructured and messy job advertisements into clean, structured JSON data.

The application identifies important job information, including job title, company name, location, required experience, salary, and contact email.

It uses Pydantic for data validation to ensure that the extracted information follows a predefined schema.

## 2. Features

- Extracts structured information from unstructured job advertisements.
- Uses Google Gemini AI for intelligent information extraction.
- Validates extracted data using Pydantic.
- Supports optional fields and returns `null` when information is missing.
- Automatically retries up to three times when JSON validation fails.
- Sends validation errors back to Gemini for correction.
- Handles empty and whitespace-only input.
- Supports job advertisements written in different languages.
- Protects the extraction task against instruction injection attempts.
- Prints JSON results to standard output and errors to standard error.

## 3. Technologies Used

- **Python:** Main programming language.
- **Google Gemini API:** AI-powered information extraction.
- **Pydantic:** Structured data validation.
- **python-dotenv:** Environment variable management.
- **uv:** Python package and dependency management.

## 4. Extracted Data Fields

The application extracts the following six fields:

| Field | Description |
|---|---|
| job_title | Advertised job position |
| company_name | Hiring company name |
| location | Job location |
| experience_years | Required experience in years |
| salary | Offered salary or salary range |
| email | Application contact email |

All fields are optional. Missing information is returned as `null`.

## 5. Project Structure

```text
messy-text-to-json/
│
├── extract.py
├── schema.py
├── prompts/
│   └── extract.txt
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

### Main Files

- `extract.py`: Main application, Gemini integration, extraction, validation, retries, and CLI.
- `schema.py`: Defines the Pydantic Extracted model.
- `prompts/extract.txt`: Contains the instructions sent to Gemini.
- `.env`: Stores private API configuration.
- `pyproject.toml`: Defines project dependencies.
- `uv.lock`: Locks dependency versions.

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/furrukhakram/messy-text-to-json.git
cd messy-text-to-json
```

### Step 2: Install dependencies

```bash
uv sync
```

### Step 3: Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_gemini_model_name
```

Replace the placeholders with your own Gemini API key and configured model name.

**Security:** Never upload your `.env` file or API key to GitHub.

## 7. How to Run

Run the application using the following command:

```bash
uv run extract.py "We are hiring a Python Developer in Islamabad. Candidates need 3 years of experience. Salary is PKR 150,000 per month. Apply at jobs@example.com."
```

## 8. Example JSON Output

```json
{
  "job_title": "Python Developer",
  "company_name": null,
  "location": "Islamabad",
  "experience_years": 3,
  "salary": "PKR 150,000 per month",
  "email": "jobs@example.com"
}
```

The output contains only structured JSON. Missing information is represented by `null`.

## 9. Validation and Retry Mechanism

The application uses Pydantic to validate the JSON response returned by Gemini.

The extraction process allows a maximum of three attempts:

1. Send the extraction prompt and job advertisement to Gemini.
2. Receive the structured JSON response.
3. Validate the response using the Pydantic model.
4. If validation fails, capture the validation error.
5. Include the error in the next prompt so Gemini can correct its response.
6. After three unsuccessful validation attempts, return a clear error.

## ## 10. Testing and Edge Cases

The application was tested using five different job advertisements and additional edge cases.

### Job Advertisement Tests
- Python Developer – Complete job information.
- Marketing Manager – Missing company, location, experience, and salary.
- Java Developer – Informal job advertisement format.
- Data Analyst – Complete job information with a salary range.
- Web Developer – Mixed English and Roman Urdu.

### Edge Case Tests
- Empty input – Correctly displays an error message.
- Junk text – Returns null values for all fields.
- Prompt injection – Ignores malicious instructions within the advertisement.
- Missing information – Represents unavailable fields as null.

### Retry Mechanism
The retry mechanism was tested using simulated invalid JSON responses. It successfully retried after a validation error and stopped after three unsuccessful attempts.
```

## 11. GitHub Repository

Project repository:

https://github.com/furrukhakram/messy-text-to-json

## 12. Author

**Farrukh Akram**

AI Agentic Course – Week 2 Assignment 2

**Project:** Messy Text to JSON ,  - a Job Post Extractor