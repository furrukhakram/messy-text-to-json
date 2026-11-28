import extract

attempts = []

def fake_ask(prompt):
    attempts.append(prompt)
    return '{"experience_years": "two"}'

extract.ask = fake_ask

try:
    extract.extract_job("Hiring a QA Engineer.")
except ValueError as error:
    print("Final error:", error)

print("Total attempts:", len(attempts))