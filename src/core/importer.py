"""
文件名：importer.py
功能说明：题库导入解析 — PDF 文字提取 + 题目结构化识别
创建日期：2026-07-15
"""

import os
import re
from typing import Optional


# ── 常量 ──────────────────────────────────────────

# 支持的题目题型标记
QUESTION_PATTERNS = [
    # "1. xxx" 或 "1、xxx" 或 "1．xxx"（全角点）
    re.compile(r'^\s*(\d+)[\.\、．]\s*'),
    # "第1题" 或 "第 1 题"
    re.compile(r'^\s*第\s*(\d+)\s*题'),
    # "单选题1." 等
    re.compile(r'^\s*[单多判]选?[题择]\s*(\d+)[\.\、]?\s*'),
]

OPTION_PATTERNS = [
    # "A. xxx" "B．xxx" 等
    re.compile(r'^\s*([A-E])[\.\、．\s]\s*(.+)'),
    # "A) xxx" 格式
    re.compile(r'^\s*([A-E])\)\s*(.+)'),
]

ANSWER_PATTERNS = [
    re.compile(r'(?:答案|参考答案|Answer)[：:]\s*([A-E]+)', re.IGNORECASE),
    re.compile(r'【(?:答案|参考答案|Answer)】\s*([A-E]+)', re.IGNORECASE),
    re.compile(r'^(?:答案|Answer)[：:]\s*([A-E]+)', re.IGNORECASE),
]

EXPLANATION_PATTERNS = [
    re.compile(r'(?:解析|答案解析|Explanation)[：:]\s*(.+)', re.IGNORECASE),
    re.compile(r'【(?:解析|答案解析|Explanation)】\s*(.+)', re.IGNORECASE),
    re.compile(r'^(?:解析|Explanation)[：:]\s*(.+)', re.IGNORECASE),
]


# ── 文本预处理 ───────────────────────────────────

def _normalize_text(text: str) -> str:
    """规范化文本：统一换行、去除多余空白"""
    # 统一 \r\n → \n
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    # 多个连续空行压缩为一个
    text = re.sub(r'\n{3,}', '\n\n', text)
    # 去除行首行尾空白
    text = '\n'.join(line.strip() for line in text.split('\n'))
    return text


def _merge_broken_lines(lines: list[str]) -> list[str]:
    """
    合并被 PDF 换行打断的行。
    仅合并真正的断行（行末非终结符，下行非标记行）。
    """
    if not lines:
        return lines

    merged = []
    buffer = lines[0]

    for i in range(1, len(lines)):
        prev = lines[i - 1]
        curr = lines[i]

        # 上一行不以选项字母结尾（如 "A." 或 "D. xxx"）
        prev_ends_opt = bool(re.search(r'[A-E][\.\、．\s)]?\s*$', prev))
        # 下一行以题目编号开头
        curr_starts_q = any(p.match(curr) for p in QUESTION_PATTERNS)
        # 下一行以选项标记开头
        curr_starts_opt = any(p.match(curr) for p in OPTION_PATTERNS)
        # 下一行是答案或解析行
        curr_is_meta = any(
            p.search(curr) for p in ANSWER_PATTERNS + EXPLANATION_PATTERNS
        )
        # 上一行以中文或字母数字结尾
        prev_zh = bool(re.search(r'[一-鿿\w]$', prev))

        can_merge = (
            prev_zh
            and not prev_ends_opt
            and not curr_starts_q
            and not curr_starts_opt
            and not curr_is_meta
        )

        if can_merge:
            buffer += curr
        else:
            merged.append(buffer)
            buffer = curr

    merged.append(buffer)
    return merged


# ── PDF 文本提取 ─────────────────────────────────

def extract_text_from_pdf(file_path: str) -> str:
    """
    从 PDF 文件中提取纯文本。

    参数：
        file_path: PDF 文件路径
    返回：
        str: 提取的文本内容
    抛出：
        ValueError: 文件不可读或非 PDF
    """
    if not os.path.exists(file_path):
        raise ValueError(f"文件不存在: {file_path}")

    if not file_path.lower().endswith('.pdf'):
        raise ValueError("仅支持 PDF 格式文件")

    try:
        import pdfplumber
    except ImportError:
        raise ImportError("请安装 pdfplumber: pip install pdfplumber")

    all_text = []
    with pdfplumber.open(file_path) as pdf:
        for page_num, page in enumerate(pdf.pages, 1):
            text = page.extract_text()
            if text:
                all_text.append(text)

    if not all_text:
        raise ValueError("PDF 中未提取到任何文字（可能是扫描版图片PDF，暂不支持自动识别）")

    raw_text = '\n'.join(all_text)
    return _normalize_text(raw_text)


# ── 题目解析 ─────────────────────────────────────

def parse_questions(text: str) -> list[dict]:
    """
    从文本中解析出题目列表。

    参数：
        text: 规范化后的文本
    返回：
        list[dict]: [{
            question_text, option_a, option_b, option_c, option_d,
            correct_answer, explanation, raw_text
        }, ...]
    """
    lines = text.split('\n')
    lines = _merge_broken_lines(lines)

    # 找到所有题目的起止位置
    question_starts = []
    for i, line in enumerate(lines):
        for pat in QUESTION_PATTERNS:
            if pat.match(line):
                question_starts.append(i)
                break

    if not question_starts:
        # 尝试用选项标记来找题目
        return _parse_by_options(lines)

    questions = []
    for idx, start in enumerate(question_starts):
        end = question_starts[idx + 1] if idx + 1 < len(question_starts) else len(lines)
        block_lines = lines[start:end]
        q = _parse_single_question(block_lines)
        if q:
            questions.append(q)

    return questions


def _parse_by_options(lines: list[str]) -> list[dict]:
    """
    备选解析策略：按选项块聚类。
    适用于没有题号的文本。
    """
    # 收集所有包含选项 A. B. C. D. 的连续行组
    questions = []
    i = 0
    while i < len(lines):
        match = re.match(r'^\s*A[\.\、．\s]', lines[i])
        if match:
            # 找这一题的题干（前面的文本）
            stem = ""
            j = i - 1
            while j >= 0 and j >= i - 5:
                # 向上找非空行作为题干
                if lines[j].strip():
                    # 排除上一题的答案/解析
                    is_meta = any(p.match(lines[j]) for p in ANSWER_PATTERNS + EXPLANATION_PATTERNS)
                    if not is_meta:
                        stem = lines[j]
                    break
                j -= 1

            # 收集 A/B/C/D 选项
            options = {}
            k = i
            while k < len(lines) and k < i + 15:
                for opt_pat in OPTION_PATTERNS:
                    opt_m = opt_pat.match(lines[k])
                    if opt_m:
                        letter = opt_m.group(1)
                        if letter not in options:
                            options[letter] = opt_m.group(2).strip()
                        break
                if not any(p.match(lines[k]) for p in OPTION_PATTERNS):
                    if options and not lines[k].strip():
                        break
                    if options and len(options) >= 4:
                        break
                k += 1

            # 找答案和解析（在选项后面的行）
            answer = ""
            explanation = ""
            for m in range(k, min(k + 8, len(lines))):
                for ap in ANSWER_PATTERNS:
                    am = ap.search(lines[m])
                    if am:
                        answer = am.group(1)
                        break
                for ep in EXPLANATION_PATTERNS:
                    em = ep.search(lines[m])
                    if em:
                        explanation = em.group(1)
                        break

            if options:
                questions.append({
                    "question_text": stem,
                    "option_a": options.get("A", ""),
                    "option_b": options.get("B", ""),
                    "option_c": options.get("C", ""),
                    "option_d": options.get("D", ""),
                    "correct_answer": answer,
                    "explanation": explanation,
                    "raw_text": "\n".join(lines[max(0, i-2):k]),
                })
            i = k
        else:
            i += 1

    return questions


def _parse_single_question(lines: list[str]) -> Optional[dict]:
    """
    解析单道题目的文本块。

    参数：
        lines: 一道题占用的所有行
    返回：
        dict 或 None
    """
    if not lines:
        return None

    # 第 0 行是题号行，去除题号得到题干首行
    stem_line = lines[0]
    for pat in QUESTION_PATTERNS:
        stem_line = pat.sub('', stem_line, count=1)

    question_text_parts = [stem_line.strip()]
    options = {}
    answer = ""
    explanation = ""
    extra_lines = []

    for line in lines[1:]:
        line_stripped = line.strip()
        if not line_stripped:
            continue

        # 检测选项行
        opt_matched = False
        for pat in OPTION_PATTERNS:
            m = pat.match(line_stripped)
            if m:
                options[m.group(1)] = m.group(2).strip()
                opt_matched = True
                break
        if opt_matched:
            continue

        # 检测答案行
        ans_matched = False
        for pat in ANSWER_PATTERNS:
            m = pat.search(line_stripped)
            if m:
                answer = m.group(1)
                ans_matched = True
                break
        if ans_matched:
            continue

        # 检测解析行
        exp_matched = False
        for pat in EXPLANATION_PATTERNS:
            m = pat.search(line_stripped)
            if m:
                explanation = m.group(1)
                exp_matched = True
                break
        if exp_matched:
            continue

        # 未被任何模式匹配，可能是题干的延续或额外信息
        extra_lines.append(line_stripped)

    # 将未识别的行归入题干（如果还没找到选项）或解析
    if extra_lines:
        if not options:
            question_text_parts.extend(extra_lines)
        elif not explanation:
            explanation = '；'.join(extra_lines)

    question_text = ' '.join(q for q in question_text_parts if q)

    # 至少要能提取到题干或选项
    if not question_text and not options:
        return None

    return {
        "question_text": question_text,
        "option_a": options.get("A", ""),
        "option_b": options.get("B", ""),
        "option_c": options.get("C", ""),
        "option_d": options.get("D", ""),
        "correct_answer": answer,
        "explanation": explanation,
        "raw_text": "\n".join(lines),
    }


# ── 解析统计 ─────────────────────────────────────

def analyze_parsed(questions: list[dict]) -> dict:
    """
    分析解析结果质量。

    返回：
        dict: {
            total: 题目总数,
            with_options: 有选项的题目数,
            with_answer: 有答案的题目数,
            with_explanation: 有解析的题目数,
            complete: 题干+选项+答案都完整的题目数,
        }
    """
    total = len(questions)
    with_options = sum(1 for q in questions if any(
        q.get(f"option_{o}") for o in ("a", "b", "c", "d")
    ))
    with_answer = sum(1 for q in questions if q.get("correct_answer"))
    with_explanation = sum(1 for q in questions if q.get("explanation"))
    complete = sum(1 for q in questions if (
        q.get("question_text") and
        any(q.get(f"option_{o}") for o in ("a", "b", "c", "d")) and
        q.get("correct_answer")
    ))

    return {
        "total": total,
        "with_options": with_options,
        "with_answer": with_answer,
        "with_explanation": with_explanation,
        "complete": complete,
    }
