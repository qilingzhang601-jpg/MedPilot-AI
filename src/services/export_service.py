"""
ExportService — 导出服务（占位 → openpyxl / reportlab）
创建日期：2026-07-21
"""

from src.services.base_service import BaseService


class ExportService(BaseService):
    """导出服务"""

    def export_excel(self, records: list[dict]) -> bytes:
        """导出答题记录为 Excel → openpyxl"""
        header = "学号,姓名,科目,章节,答题时间,是否正确\n"
        rows = "\n".join(
            f"{r.get('student_id','')},{r.get('student_name','')},"
            f"{r.get('subject_name','')},{r.get('chapter_name','')},"
            f"{r.get('answered_at','')},{r.get('is_correct','')}"
            for r in records
        )
        return (header + rows).encode("utf-8-sig")

    def export_results(self, results: list[dict]) -> bytes:
        """导出成绩单 → openpyxl"""
        h = "科目,正确数,总题数,正确率\n"
        rows = "\n".join(f"{r['subject']},{r['correct']},{r['total']},{r['rate']:.0%}" for r in results)
        return (h + rows).encode("utf-8-sig")

    def export_report(self, stats: dict) -> str:
        """导出学习报告文本"""
        return (
            f"MedPilot AI 学习报告\n"
            f"{'='*30}\n"
            f"累计答题：{stats.get('total_answers', 0)} 题\n"
            f"正确率：{stats.get('correct_rate', 0):.0%}\n"
            f"连续学习：{stats.get('streak_days', 0)} 天\n"
        )

    def export_pdf(self, records: list[dict]) -> bytes:
        """导出 PDF → reportlab（占位）"""
        return b"%PDF-placeholder"
