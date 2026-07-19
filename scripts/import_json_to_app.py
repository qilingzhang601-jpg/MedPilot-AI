"""
文件名：import_json_to_app.py
功能说明：将 AI 提取的 JSON 题目导入应用数据库（medexam.db）
用法：python scripts/import_json_to_app.py <json路径> <章节名称>
示例：python scripts/import_json_to_app.py C:/Users/67466/Desktop/qa_result_cleaned.json "内分泌与甲状腺疾病"
创建日期：2026-07-17
"""

import sys
import os
import re
import json

# 修复 Windows 终端编码问题
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.core.database import get_db, init_database


def parse_question_text(text: str) -> dict:
    """
    从 "题干\nA:选项A B:选项B C:选项C D:选项D" 格式中提取各字段。
    """
    result = {
        "question_text": "",
        "option_a": "", "option_b": "", "option_c": "", "option_d": "",
    }

    # 找第一个选项标记的位置，之前的是题干
    opt_match = re.search(r'[A-D]:', text)
    if opt_match:
        stem = text[:opt_match.start()].strip()
        # 去掉题号（如 "1. " 或 "1、")
        stem = re.sub(r'^\s*\d+[\.\、．]\s*', '', stem)
        result["question_text"] = stem

        # 提取各选项
        options_part = text[opt_match.start():]
        for letter in ['A', 'B', 'C', 'D']:
            pattern = rf'{letter}:([^A-D]*)'
            m = re.search(pattern, options_part)
            if m:
                result[f"option_{letter.lower()}"] = m.group(1).strip()
    else:
        result["question_text"] = text.strip()

    return result


def import_from_json(json_path: str, chapter_name: str, db_path: str = None):
    """
    从 JSON 文件批量导入题目到应用数据库。

    参数：
        json_path: JSON 文件路径
        chapter_name: 目标章节名称（如不存在则自动创建）
        db_path: 数据库路径（默认使用应用默认路径）
    """
    # 读取 JSON
    if not os.path.exists(json_path):
        print(f"❌ 文件不存在: {json_path}")
        return

    with open(json_path, 'r', encoding='utf-8') as f:
        questions = json.load(f)

    print(f"📂 读取到 {len(questions)} 道题目")

    # 初始化数据库
    if db_path:
        db = get_db(db_path)
    else:
        db = get_db()

    # 确保西医综合科目存在（subject_id=1）
    subjects = db.get_subjects()
    subject_id = None
    for s in subjects:
        if s["name"] == "西医综合":
            subject_id = s["id"]
            break

    if subject_id is None:
        print("❌ 未找到「西医综合」科目，请先运行应用初始化数据库")
        return

    # 查找或创建章节
    chapters = db.get_chapters_by_subject(subject_id)
    chapter_id = None
    max_order = 0
    for ch in chapters:
        max_order = max(max_order, ch.get("order_num", 0))
        if ch["name"] == chapter_name:
            chapter_id = ch["id"]
            break

    if chapter_id is None:
        # 插入新章节
        new_order = max_order + 1
        row_id = db._execute(
            "INSERT INTO chapters (subject_id, name, order_num) VALUES (?, ?, ?)",
            (subject_id, chapter_name, new_order)
        )
        chapter_id = row_id
        print(f"📁 新建章节：「{chapter_name}」(id={chapter_id})")
    else:
        print(f"📁 使用已有章节：「{chapter_name}」(id={chapter_id})")

    # 批量解析并导入
    imported = 0
    skipped = 0
    for q in questions:
        stem_info = parse_question_text(q.get("question", ""))
        answer = q.get("answer", "").strip().upper()
        explanation = q.get("explanation", "").strip()
        source = q.get("source", os.path.basename(json_path))

        if not stem_info["question_text"] or not answer:
            skipped += 1
            continue

        db._execute("""
            INSERT INTO questions
                (chapter_id, question_text,
                 option_a, option_b, option_c, option_d,
                 correct_answer, explanation, source)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            chapter_id,
            stem_info["question_text"],
            stem_info["option_a"],
            stem_info["option_b"],
            stem_info["option_c"],
            stem_info["option_d"],
            answer,
            explanation,
            source,
        ))
        imported += 1

    print(f"✅ 导入完成！成功 {imported} 道" + (f"，跳过 {skipped} 道" if skipped else ""))
    print(f"   章节：「{chapter_name}」→ 共 {imported} 题")

    # 验证
    count = db.get_question_count_for_chapter(chapter_id)
    print(f"   验证：该章节现在共有 {count} 道题目")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("用法：python scripts/import_json_to_app.py <JSON文件路径> <章节名称>")
        print("示例：python scripts/import_json_to_app.py qa_result_cleaned.json \"内分泌与甲状腺疾病\"")
        sys.exit(1)

    json_path = sys.argv[1]
    chapter_name = sys.argv[2]
    import_from_json(json_path, chapter_name)
