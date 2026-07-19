"""
文件名：import_page.py
功能说明：题库导入页 — 文件选择、解析预览、章节指派、确认导入（视觉翻新版）
创建日期：2026-06-10
最后更新：2026-07-17 — 视觉全面翻新
"""

import os

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QFileDialog, QComboBox, QTableWidget, QTableWidgetItem,
    QHeaderView, QMessageBox, QProgressBar,
)
from PyQt6.QtCore import Qt

from src.core.importer import (
    extract_text_from_pdf, parse_questions, analyze_parsed,
)
from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts


class ImportPage(QWidget):
    """题库导入页"""

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._file_path = None
        self._parsed_questions = []
        self._build_ui()

    # ── UI 构建 ───────────────────────────────────

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN
        )
        layout.setSpacing(ThemeDimens.SECTION_SPACING)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # 标题
        title = QLabel("导入题库")
        title.setStyleSheet(
            f"font-size: {ThemeFonts.SIZE_XL}px; font-weight: bold;"
            f"color: {ThemeColors.TEXT_PRIMARY};"
        )
        layout.addWidget(title)

        # 文件选择区
        layout.addWidget(self._build_file_picker())

        # 解析进度
        self._progress = QProgressBar()
        self._progress.setMaximumHeight(4)
        self._progress.setVisible(False)
        layout.addWidget(self._progress)

        # 解析结果概览
        self._result_frame = self._build_result_frame()
        self._result_frame.setVisible(False)
        layout.addWidget(self._result_frame)

        # 章节指派
        self._assign_frame = self._build_assign_frame()
        self._assign_frame.setVisible(False)
        layout.addWidget(self._assign_frame)

        # 题目预览表
        self._preview_table = QTableWidget()
        self._preview_table.setVisible(False)
        self._preview_table.setMinimumHeight(200)
        self._preview_table.setColumnCount(3)
        self._preview_table.setHorizontalHeaderLabels(["题干", "答案", "解析"])
        self._preview_table.horizontalHeader().setSectionResizeMode(
            0, QHeaderView.ResizeMode.Stretch
        )
        self._preview_table.horizontalHeader().setSectionResizeMode(
            1, QHeaderView.ResizeMode.Fixed
        )
        self._preview_table.horizontalHeader().setSectionResizeMode(
            2, QHeaderView.ResizeMode.Fixed
        )
        self._preview_table.setColumnWidth(1, 60)
        self._preview_table.setColumnWidth(2, 240)
        self._preview_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self._preview_table.setAlternatingRowColors(True)
        layout.addWidget(self._preview_table)

        layout.addStretch()

    def _build_file_picker(self):
        """文件选择区域（GlassCard 样式）"""
        frame = QFrame()
        frame.setObjectName("importDropZone")

        vbox = QVBoxLayout(frame)
        vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.setSpacing(8)

        icon = QLabel("📂")
        icon.setStyleSheet("font-size: 28px; background: transparent;")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(icon)

        hint = QLabel("支持 PDF / Excel / Word / TXT 格式")
        hint.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
        )
        hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(hint)

        self._file_label = QLabel("点击选择文件或拖拽到此处")
        self._file_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        self._file_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(self._file_label)

        btn_layout = QHBoxLayout()
        btn_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        select_btn = QPushButton("选择文件")
        select_btn.setObjectName("primaryBtn")
        select_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        select_btn.clicked.connect(self._on_select_file)
        btn_layout.addWidget(select_btn)

        vbox.addLayout(btn_layout)
        return frame

    def _build_result_frame(self):
        """解析结果概览"""
        frame = GlassCard()
        vbox = QVBoxLayout(frame)
        vbox.setContentsMargins(16, 12, 16, 12)
        vbox.setSpacing(6)

        self._result_title = QLabel()
        self._result_title.setStyleSheet(
            f"font-size: {ThemeFonts.SIZE_MD}px; font-weight: bold;"
            f"color: {ThemeColors.TEXT_PRIMARY}; background: transparent;"
        )
        vbox.addWidget(self._result_title)

        self._result_detail = QLabel()
        self._result_detail.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        self._result_detail.setWordWrap(True)
        vbox.addWidget(self._result_detail)

        return frame

    def _build_assign_frame(self):
        """章节指派区域"""
        frame = GlassCard()
        hbox = QHBoxLayout(frame)
        hbox.setContentsMargins(16, 12, 16, 12)
        hbox.setSpacing(12)

        hbox.addWidget(QLabel("导入到："))
        hbox.addWidget(QLabel("科目"))
        self._subject_combo = QComboBox()
        self._subject_combo.setMinimumWidth(120)
        self._subject_combo.currentIndexChanged.connect(self._on_subject_changed)
        hbox.addWidget(self._subject_combo)

        hbox.addWidget(QLabel("章节"))
        self._chapter_combo = QComboBox()
        self._chapter_combo.setMinimumWidth(160)
        hbox.addWidget(self._chapter_combo)

        hbox.addStretch()

        self._import_btn = QPushButton("确认导入")
        self._import_btn.setObjectName("successBtn")
        self._import_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._import_btn.clicked.connect(self._on_import)
        hbox.addWidget(self._import_btn)

        return frame

    # ── 文件选择 ──────────────────────────────────

    def _on_select_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "选择题目文件", "",
            "题库文件 (*.pdf *.xlsx *.xls *.docx *.txt);;所有文件 (*.*)"
        )
        if not path:
            return

        self._file_path = path
        self._file_label.setText(os.path.basename(path))
        self._parse_file()

    def _parse_file(self):
        """解析文件"""
        if not self._file_path:
            return

        self._progress.setVisible(True)
        self._progress.setRange(0, 0)

        try:
            ext = os.path.splitext(self._file_path)[1].lower()

            if ext == '.pdf':
                text = extract_text_from_pdf(self._file_path)
            elif ext in ('.txt',):
                with open(self._file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
            elif ext in ('.xlsx', '.xls'):
                self._parse_excel()
                return
            else:
                QMessageBox.warning(
                    self, "格式不支持",
                    f"暂不支持 {ext} 格式，请使用 PDF / Excel / TXT 格式。"
                )
                self._progress.setVisible(False)
                return

            debug_path = os.path.join(
                os.path.dirname(self._file_path) if os.path.dirname(self._file_path) else ".",
                "_pdf_extracted.txt"
            )
            with open(debug_path, 'w', encoding='utf-8') as f:
                f.write(text)

            self._parsed_questions = parse_questions(text)
            self._show_result()

        except ValueError as e:
            QMessageBox.warning(self, "解析失败", str(e))
        except Exception as e:
            QMessageBox.critical(
                self, "错误",
                f"文件解析出错：{e}\n\n请确认文件格式正确，或尝试其他文件。"
            )
        finally:
            self._progress.setVisible(False)

    def _parse_excel(self):
        """解析 Excel 文件"""
        try:
            import openpyxl
        except ImportError:
            QMessageBox.warning(self, "缺少依赖", "请安装 openpyxl: pip install openpyxl")
            self._progress.setVisible(False)
            return

        try:
            wb = openpyxl.load_workbook(self._file_path, data_only=True)
            ws = wb.active

            headers = []
            for cell in ws[1]:
                headers.append(str(cell.value or '').strip())

            col_map = {}
            for i, h in enumerate(headers):
                h_lower = h.lower()
                if any(kw in h_lower for kw in ('题干', '题目', 'question', 'stem')):
                    col_map['stem'] = i
                elif any(kw in h_lower for kw in ('选项a', 'a', 'option_a', 'option a')):
                    col_map['opt_a'] = i
                elif any(kw in h_lower for kw in ('选项b', 'b', 'option_b', 'option b')):
                    col_map['opt_b'] = i
                elif any(kw in h_lower for kw in ('选项c', 'c', 'option_c', 'option c')):
                    col_map['opt_c'] = i
                elif any(kw in h_lower for kw in ('选项d', 'd', 'option_d', 'option d')):
                    col_map['opt_d'] = i
                elif any(kw in h_lower for kw in ('答案', '正确答案', 'answer')):
                    col_map['answer'] = i
                elif any(kw in h_lower for kw in ('解析', '解释', 'explanation')):
                    col_map['explanation'] = i

            questions = []
            for row in ws.iter_rows(min_row=2, values_only=True):
                if not row or not any(cell for cell in row):
                    continue
                q = {
                    "question_text": str(row[col_map['stem']]).strip() if 'stem' in col_map and row[col_map['stem']] else "",
                    "option_a": str(row[col_map['opt_a']]).strip() if 'opt_a' in col_map and row[col_map['opt_a']] else "",
                    "option_b": str(row[col_map['opt_b']]).strip() if 'opt_b' in col_map and row[col_map['opt_b']] else "",
                    "option_c": str(row[col_map['opt_c']]).strip() if 'opt_c' in col_map and row[col_map['opt_c']] else "",
                    "option_d": str(row[col_map['opt_d']]).strip() if 'opt_d' in col_map and row[col_map['opt_d']] else "",
                    "correct_answer": str(row[col_map['answer']]).strip().upper() if 'answer' in col_map and row[col_map['answer']] else "",
                    "explanation": str(row[col_map['explanation']]).strip() if 'explanation' in col_map and row[col_map['explanation']] else "",
                    "raw_text": "",
                }
                if q["question_text"]:
                    questions.append(q)

            if not questions:
                QMessageBox.warning(
                    self, "未识别题目",
                    "Excel 中未找到有效题目数据。\n"
                    "请确保包含以下列：题干、选项A、选项B、选项C、选项D、答案、解析"
                )
                self._progress.setVisible(False)
                return

            self._parsed_questions = questions
            self._show_result()

        except Exception as e:
            QMessageBox.critical(self, "Excel 解析错误", f"解析 Excel 文件失败：{e}")
        finally:
            self._progress.setVisible(False)

    # ── 结果显示 ──────────────────────────────────

    def _show_result(self):
        """展示解析结果"""
        if not self._parsed_questions:
            QMessageBox.information(
                self, "无结果",
                "未从文件中识别到任何题目。\n\n请确认文件格式后重试。"
            )
            return

        analysis = analyze_parsed(self._parsed_questions)

        total = analysis["total"]
        complete = analysis["complete"]
        has_opt = analysis["with_options"]
        has_ans = analysis["with_answer"]

        self._result_title.setText(
            f"识别到 {total} 道题目（{complete} 道完整）"
        )

        detail_parts = []
        if has_opt < total:
            detail_parts.append(f"⚠ {total - has_opt} 道缺少选项")
        if has_ans < total:
            detail_parts.append(f"⚠ {total - has_ans} 道缺少答案")
        if not detail_parts:
            detail_parts.append("✅ 所有题目结构完整，可以直接导入")
        self._result_detail.setText('  |  '.join(detail_parts))

        self._result_frame.setVisible(True)
        self._load_subjects()
        self._assign_frame.setVisible(True)
        self._fill_preview_table()
        self._preview_table.setVisible(True)

    def _fill_preview_table(self):
        """填充预览表格"""
        preview = self._parsed_questions[:20]
        self._preview_table.setRowCount(len(preview))

        for i, q in enumerate(preview):
            stem = q.get("question_text", "")
            if len(stem) > 60:
                stem = stem[:60] + "…"
            self._preview_table.setItem(i, 0, QTableWidgetItem(f"{i+1}. {stem}"))

            ans = q.get("correct_answer", "?")
            ans_item = QTableWidgetItem(ans)
            ans_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if not ans:
                ans_item.setText("?")
                ans_item.setForeground(Qt.GlobalColor.red)
            else:
                ans_item.setForeground(Qt.GlobalColor.darkGreen)
            self._preview_table.setItem(i, 1, ans_item)

            exp = q.get("explanation", "")
            if len(exp) > 40:
                exp = exp[:40] + "…"
            self._preview_table.setItem(i, 2, QTableWidgetItem(exp))

    # ── 章节选择 ──────────────────────────────────

    def _load_subjects(self):
        """加载科目列表"""
        self._subject_combo.blockSignals(True)
        self._subject_combo.clear()

        if self._db:
            subjects = self._db.get_subjects()
            for s in subjects:
                self._subject_combo.addItem(
                    f"{s['icon']} {s['name']}", s['id']
                )

        self._subject_combo.blockSignals(False)
        self._on_subject_changed(0)

    def _on_subject_changed(self, index: int):
        """科目切换时刷新章节列表"""
        self._chapter_combo.clear()
        if index < 0:
            return

        subject_id = self._subject_combo.currentData()
        if subject_id is None or self._db is None:
            return

        chapters = self._db.get_chapters_by_subject(subject_id)
        for c in chapters:
            self._chapter_combo.addItem(c['name'], c['id'])

    # ── 导入执行 ──────────────────────────────────

    def _on_import(self):
        """执行导入"""
        if not self._parsed_questions:
            return

        chapter_id = self._chapter_combo.currentData()
        if chapter_id is None:
            QMessageBox.warning(self, "请选择章节", "请先选择要导入到哪个科目的哪个章节。")
            return

        valid = [
            q for q in self._parsed_questions
            if q.get("question_text") and q.get("correct_answer")
        ]
        if not valid:
            QMessageBox.warning(
                self, "无有效题目",
                "没有找到同时包含题干和答案的题目，无法导入。"
            )
            return

        skipped = len(self._parsed_questions) - len(valid)
        source = os.path.basename(self._file_path) if self._file_path else ""
        for q in valid:
            q["chapter_id"] = chapter_id
            q["source"] = source

        try:
            count = self._db.insert_questions(valid)

            msg = f"成功导入 {count} 道题目！"
            if skipped > 0:
                msg += f"\n（跳过了 {skipped} 道不完整的题目）"

            QMessageBox.information(self, "导入成功", msg)

            # 重置状态
            self._parsed_questions = []
            self._file_path = None
            self._file_label.setText("点击选择文件或拖拽到此处")
            self._result_frame.setVisible(False)
            self._assign_frame.setVisible(False)
            self._preview_table.setVisible(False)
            self._preview_table.setRowCount(0)

        except Exception as e:
            QMessageBox.critical(self, "导入失败", f"保存到数据库时出错：{e}")
