import os
import sys
import json

from dotenv import load_dotenv
from google import genai
from pydantic import ValidationError

from schema import Extracted

# Load variables from .env file
load_dotenv()

# Read Gemini configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")

# Check whether API configuration exists
if not GEMINI_API_KEY or not GEMINI_MODEL:
    print(
        "Error: GEMINI_API_KEY or GEMINI_MODEL is missing in .env",
        file=sys.stderr
    )
    sys.exit(1)

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

def ask(prompt):
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": Extracted,
        },
    )
    return response.text
def load_prompt():
    with open("prompts/extract.txt", "r", encoding="utf-8") as file:
        return file.read()


def build_extraction_prompt(job_text, previous_error=None):
    prompt = load_prompt()

    full_prompt = f"""
{prompt}

JOB ADVERTISEMENT:
{job_text}
"""

    if previous_error:
        full_prompt += f"""

Your previous response failed validation.

Validation error:
{previous_error}

Please correct the response and return valid structured JSON.
"""

    return full_prompt

def extract_job(job_text):
    previous_error = None

    for attempt in range(3):
        prompt =    build_extraction_prompt(job_text, previous_error)

        try:
            response_text = ask(prompt)

            extracted_data = Extracted.model_validate_json(response_text)

            return extracted_data

        except ValidationError as error:
            previous_error = str(error)

    raise ValueError("Failed to extract valid job data after 3 attempts.")
def main():
    if len(sys.argv) < 2:
        print(
            'Usage: uv run extract.py "Paste job advertisement here"',
            file=sys.stderr
        )
        sys.exit(1)

    job_text = " ".join(sys.argv[1:]).strip()

    if not job_text:
        print("Error: Job advertisement cannot be empty.", file=sys.stderr)
        sys.exit(1)

    try:
        extracted_data = extract_job(job_text)

        print(extracted_data.model_dump_json(indent=2))

    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
