"""Debug: trace parsing of test_sample.txt"""
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from src.core.importer import (
    parse_questions, analyze_parsed, _normalize_text, _merge_broken_lines
)

with open("test_sample.txt", "r", encoding="utf-8") as f:
    raw = f.read()

# Step 1: normalize
text = _normalize_text(raw)
lines = text.split("\n")
print(f"=== After normalize: {len(lines)} lines ===")
for i, l in enumerate(lines[:15]):
    print(f"  [{i}] {repr(l[:80])}")

# Step 2: merge
merged = _merge_broken_lines(lines)
print(f"\n=== After merge: {len(merged)} lines ===")
for i, l in enumerate(merged[:12]):
    print(f"  [{i}] {repr(l[:80])}")

# Step 3: parse
questions = parse_questions(text)
print(f"\n=== Parsed: {len(questions)} questions ===")

for i, q in enumerate(questions[:3]):
    print(f"\n--- Q{i+1} ---")
    for k, v in q.items():
        val = repr(v) if v else "EMPTY"
        print(f"  {k}: {val[:100]}")

analysis = analyze_parsed(questions)
print(f"\n=== Analysis ===")
print(json.dumps(analysis, ensure_ascii=False, indent=2))
