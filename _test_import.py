"""End-to-end test: parse + import to database"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from src.core.importer import parse_questions, analyze_parsed
from src.core.database import init_database, get_db

# 1. Parse
with open("test_sample.txt", "r", encoding="utf-8") as f:
    questions = parse_questions(f.read())

print(f"Parsed: {len(questions)} questions")

# 2. Check what the import page checks
valid = [q for q in questions if q.get("question_text") and q.get("correct_answer")]
print(f"Valid (has stem + answer): {len(valid)}")

# Show first question details
if questions:
    q = questions[0]
    print(f"\nQ1 stem: {repr(q.get('question_text',''))[:80]}")
    print(f"Q1 ans: {repr(q.get('correct_answer',''))}")

# 3. Import to database
init_database()
db = get_db()

for q in questions:
    q["chapter_id"] = 1
    q["source"] = "test_sample.txt"

count = db.insert_questions(questions)
print(f"\nInserted: {count}")

# 4. Verify
print(f"Subject 1 chapters:")
for c in db.get_chapters_by_subject(1):
    print(f"  {c['name']}: {c['question_count']} questions")

print("\nDONE - import flow works!")
