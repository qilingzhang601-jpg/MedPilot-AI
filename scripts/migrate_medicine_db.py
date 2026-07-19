"""
文件名：migrate_medicine_db.py
功能说明：将 medicine.db 中的题目迁移到应用 medexam.db
用法：python scripts/migrate_medicine_db.py
创建日期：2026-07-17
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import sqlite3

MEDICINE_DB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "medicine.db")
MEDEXAM_DB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "medexam.db")

def main():
    print("=== 检查 medicine.db ===")
    src = sqlite3.connect(MEDICINE_DB)
    src.row_factory = sqlite3.Row
    cur = src.cursor()

    # 查看表结构
    cur.execute("SELECT name, sql FROM sqlite_master WHERE type='table'")
    tables = cur.fetchall()
    for t in tables:
        print(f"Table: {t['name']}")
        print(f"  SQL: {t['sql'][:200]}")

    # 查看 chapter 分布
    cur.execute("SELECT chapter_id, COUNT(*) as cnt FROM questions GROUP BY chapter_id ORDER BY chapter_id")
    dist = cur.fetchall()
    print(f"\nChapter distribution ({len(dist)} chapters):")
    for d in dist:
        # 查看各 chapter 的 source
        cur.execute("SELECT DISTINCT source FROM questions WHERE chapter_id=?", (d['chapter_id'],))
        sources = [r[0] for r in cur.fetchall()]
        print(f"  ch{d['chapter_id']}: {d['cnt']} questions, sources: {sources}")

    # 查看总题数
    cur.execute("SELECT COUNT(*) as cnt FROM questions")
    total = cur.fetchone()['cnt']
    print(f"\nTotal: {total} questions")

    src.close()

    # --- 开始迁移 ---
    print("\n=== 迁移到 medexam.db ===")
    from src.core.database import get_db
    dst = get_db(MEDEXAM_DB)

    # 确保西医综合及其章节存在
    subjects = dst.get_subjects()
    subject_id = None
    for s in subjects:
        if s['name'] == '西医综合':
            subject_id = s['id']
            break
    if not subject_id:
        print("ERROR: 西医综合 not found")
        return

    # 获取现有章节
    existing_chapters = {c['name']: c for c in dst.get_chapters_by_subject(subject_id)}

    # 为每个 medicine.db 的 chapter_id 创建对应章节
    # chapter_id 1 -> 如果属于甲状腺相关内容就用已有章节
    chapter_names = {
        1: "外科精题",
        # 如有更多 chapter_id 在此补充
    }

    # 如果没有 chapter 名称，默认给一个
    for d in dist:
        cid = d['chapter_id']
        if cid not in chapter_names:
            chapter_names[cid] = f"题库-第{cid}章"

    # 创建不存在的章节
    chapter_id_map = {}
    max_order = max((c.get('order_num', 0) for c in existing_chapters.values()), default=0)

    for cid, cname in chapter_names.items():
        if cid not in [d['chapter_id'] for d in dist]:
            continue
        if cname in existing_chapters:
            chapter_id_map[cid] = existing_chapters[cname]['id']
        else:
            max_order += 1
            new_id = dst._execute(
                "INSERT INTO chapters (subject_id, name, order_num) VALUES (?, ?, ?)",
                (subject_id, cname, max_order)
            )
            chapter_id_map[cid] = new_id
            print(f"  Created chapter: {cname} (id={new_id})")

    # 迁移题目
    src = sqlite3.connect(MEDICINE_DB)
    src.row_factory = sqlite3.Row

    total_imported = 0
    total_skipped = 0
    for d in dist:
        src_cid = d['chapter_id']
        dst_cid = chapter_id_map[src_cid]

        cur = src.execute(
            "SELECT * FROM questions WHERE chapter_id=?",
            (src_cid,)
        )
        batch = []
        for row in cur:
            q_text = row['question_text'] or ''
            ans = (row['correct_answer'] or '').strip().upper()
            if not q_text or not ans:
                total_skipped += 1
                continue
            batch.append((
                dst_cid, q_text,
                row['option_a'] or '', row['option_b'] or '',
                row['option_c'] or '', row['option_d'] or '',
                ans,
                row['explanation'] or '',
                row['source'] or '',
            ))

        # 批量插入
        if batch:
            with dst._connect() as conn:
                conn.executemany("""
                    INSERT INTO questions
                        (chapter_id, question_text,
                         option_a, option_b, option_c, option_d,
                         correct_answer, explanation, source)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, batch)
            total_imported += len(batch)

    src.close()

    print(f"\nDone: {total_imported} imported, {total_skipped} skipped")

    # 验证
    print("\n=== Verification ===")
    for ch in dst.get_chapters_by_subject(subject_id):
        if ch['question_count'] > 0:
            print(f"  [{ch['id']}] {ch['name']}: {ch['question_count']} questions")


if __name__ == "__main__":
    main()
