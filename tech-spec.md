# 技术规范文档（Tech Spec）

**版本：** v1.0
**创建日期：** 2026-06-07

---

## 一、技术选型

| 层级 | 选型 | 说明 |
|------|------|------|
| 编程语言 | Python 3.11+ | 生态丰富，适合快速开发 |
| GUI 框架 | PyQt6 | 跨平台桌面 UI，支持 Windows 原生风格 |
| 数据库 | SQLite 3 | 本地文件数据库，零配置，无需安装服务 |
| PDF 解析 | pdfplumber | 文字提取准确，支持表格 |
| Word 解析 | python-docx | 官方支持的 .docx 读写库 |
| Excel 解析 | openpyxl | .xlsx 读写标准库 |
| 数据操作 | 内置 sqlite3 模块 | 无需额外 ORM |
| 打包工具 | PyInstaller | 打包为 .exe，用户无需安装 Python |
| 图表绘制 | PyQtGraph 或 matplotlib | 学习统计图表 |

---

## 二、项目目录结构

```
medexam/
├── CLAUDE.md               # AI助手工作指引（本文件索引）
├── main.py                 # 程序入口
├── requirements.txt        # Python 依赖列表
├── medexam.db              # SQLite 数据库（运行后自动生成）
│
├── src/                    # 源代码
│   ├── ui/                 # 界面模块
│   │   ├── main_window.py  # 主窗口
│   │   ├── home_page.py    # 首页
│   │   ├── chapter_page.py # 闯关页
│   │   ├── quiz_page.py    # 答题页
│   │   ├── import_page.py  # 导入页
│   │   └── wrong_page.py   # 错题本页
│   ├── core/               # 核心逻辑
│   │   ├── database.py     # 数据库操作
│   │   ├── importer.py     # 题库导入解析
│   │   ├── quiz_engine.py  # 答题逻辑
│   │   └── review_engine.py# 遗忘曲线复习逻辑
│   └── utils/              # 工具函数
│       └── helpers.py
│
├── assets/                 # 静态资源
│   ├── icons/
│   └── styles/
│       └── main.qss        # Qt 样式表
│
├── docs/                   # 项目文档
└── logs/                   # 开发日志
```

---

## 三、数据库设计

### 表：subjects（科目）
```sql
CREATE TABLE subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,          -- 科目名称（西综/英语/政治）
    icon TEXT,                   -- 图标字符
    color TEXT                   -- 主题色 hex
);
```

### 表：chapters（章节）
```sql
CREATE TABLE chapters (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject_id INTEGER NOT NULL,
    name TEXT NOT NULL,          -- 章节名称
    order_num INTEGER,           -- 排序序号
    unlock_threshold REAL DEFAULT 0.6,  -- 解锁所需正确率
    FOREIGN KEY (subject_id) REFERENCES subjects(id)
);
```

### 表：questions（题目）
```sql
CREATE TABLE questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    chapter_id INTEGER NOT NULL,
    question_text TEXT NOT NULL, -- 题干
    option_a TEXT,
    option_b TEXT,
    option_c TEXT,
    option_d TEXT,
    correct_answer TEXT NOT NULL,-- 正确选项（A/B/C/D）
    explanation TEXT,            -- 解析
    source TEXT,                 -- 来源文件名
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (chapter_id) REFERENCES chapters(id)
);
```

### 表：answer_records（答题记录）
```sql
CREATE TABLE answer_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id INTEGER NOT NULL,
    user_answer TEXT,
    is_correct INTEGER,          -- 0/1
    answered_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    session_type TEXT,           -- 'chapter'/'exam'/'review'
    FOREIGN KEY (question_id) REFERENCES questions(id)
);
```

### 表：review_schedule（复习计划）
```sql
CREATE TABLE review_schedule (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question_id INTEGER NOT NULL UNIQUE,
    wrong_count INTEGER DEFAULT 0,
    correct_streak INTEGER DEFAULT 0,  -- 连续答对次数
    next_review_date DATE,             -- 下次推送日期
    is_mastered INTEGER DEFAULT 0,     -- 是否已掌握
    FOREIGN KEY (question_id) REFERENCES questions(id)
);
```

---

## 四、遗忘曲线算法

```python
REVIEW_INTERVALS = {
    1: 1,   # 第1次答错，1天后复习
    2: 3,   # 第2次答错，3天后复习
    3: 7,   # 第3次答错，7天后复习
    4: 14,  # 第4次答错，14天后复习
}
MASTERY_THRESHOLD = 3  # 连续答对3次视为掌握
```

---

## 五、打包说明

```bash
# 安装 PyInstaller
pip install pyinstaller

# 打包为单文件 exe
pyinstaller --onefile --windowed --name="考研备战助手" main.py
```

打包后产物在 `dist/` 目录下，双击即可运行，无需安装 Python。
