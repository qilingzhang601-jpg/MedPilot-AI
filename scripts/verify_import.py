import sys
sys.path.insert(0, '.')
from src.core.database import get_db
db = get_db()
print("=== Chapters under XiZong ===")
for ch in db.get_chapters_by_subject(1):
    print(f"  [{ch['id']}] {ch['name']} - {ch['question_count']} questions")

print("\n=== Stats ===")
stats = db.get_home_stats()
print(f"Total answers: {stats['total_answers']}")
print(f"Total questions imported: check chapters above")
