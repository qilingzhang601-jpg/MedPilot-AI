"""临时脚本：测试解析器"""
from src.core.importer import parse_questions, analyze_parsed, _normalize_text

sample = """1. What is the cause of cirrhosis?
A. Alcohol
B. Virus
C. Both
D. None
Answer: C
Explanation: Both alcohol and virus can cause cirrhosis.

2. Most common cause of MI?
A. Atherosclerosis
B. Embolism
C. Vasospasm
D. Trauma
Answer: A
Explanation: Atherosclerosis is the most common cause of myocardial infarction.
"""

text = _normalize_text(sample)
lines = text.split("\n")
print("Lines:", len(lines))
for i, l in enumerate(lines):
    print(f"  [{i}] {repr(l)}")

questions = parse_questions(text)
print("\nQuestions found:", len(questions))
analysis = analyze_parsed(questions)
print("Analysis:", analysis)

for i, q in enumerate(questions):
    print(f"\n=== Q{i+1} ===")
    for k, v in q.items():
        if v:
            print(f"  {k}: {repr(v)[:120]}")
