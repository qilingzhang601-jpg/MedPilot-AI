# UI Components — 组件目录

**版本：** v2.0
**创建日期：** 2026-07-18
**说明：** 每个组件的职责、API、使用方式。

---

## 组件架构

```
widgets/
├── base/              ← 原子组件（无业务依赖）
│   ├── base_card.py   ← BaseCard：所有卡片的布局基座
│   ├── button.py      ← (计划中)
│   ├── tag.py         ← (计划中)
│   └── progress.py    ← (计划中)
│
├── dashboard/         ← 仪表盘卡片（继承 BaseCard）
│   ├── hero_card.py   ← (计划中)
│   ├── ai_score_card.py ← (计划中)
│   └── ...
│
└── charts/            ← 图表组件
    └── donut_chart.py ← 环形进度图
```

---

## BaseCard

**路径：** `src/ui/widgets/base/base_card.py`
**基类：** `QWidget`
**职责：** 提供 Header / Body / Footer 三段式布局骨架。

### API

| 方法 | 参数 | 说明 |
|------|------|------|
| `setTitle(text)` | `str` | 设置标题 |
| `setSubtitle(text)` | `str` | 设置副标题 |
| `setIcon(text)` | `str` | 设置图标（emoji） |
| `addActionWidget(w)` | `QWidget` | Header 右侧添加操作组件 |
| `setContent(w)` | `QWidget` | 设置 Body 内容 |
| `contentLayout()` | → `QVBoxLayout` | 获取 Body 布局 |
| `addFooterWidget(w)` | `QWidget` | Footer 添加组件 |
| `footerLayout()` | → `QVBoxLayout` | 获取 Footer 布局 |

### 子类化

```python
class HeroCard(BaseCard):
    def __init__(self):
        super().__init__()
        self.setIcon("☀️")
        self.setTitle("早上好")
        # ...
```

---

## GlassCard (V1)

**路径：** `src/ui/widgets/glass_card.py`
**基类：** `QFrame`
**职责：** 毛玻璃卡片 — 半透明背景 + 阴影。通过全局 QSS `#glassCard` 控制样式。

### 用法

```python
card = GlassCard()
layout = QVBoxLayout(card)
layout.addWidget(some_widget)
```

---

## DonutChart

**路径：** `src/ui/widgets/donut_chart.py`
**基类：** `QWidget`
**职责：** 环形进度图 — 纯 QPainter 绘制。

### API

| 方法 | 说明 |
|------|------|
| `set_value(v: float)` | 设置进度 0.0~1.0 |
| `set_color(c: str)` | 设置环形颜色 |

---

## GradientBackground

**路径：** `src/ui/widgets/gradient_bg.py`
**基类：** `QWidget`
**职责：** 渐变背景容器。

---

## HeroCard (计划中)

**路径：** `src/ui/widgets/dashboard/hero_card.py`（待创建）
**基类：** `BaseCard`
**职责：** 首页顶部欢迎卡片。

预期 API：`setGreeting()` / `setUserName()` / `setDescription()`

---

## 页面组件

| 组件 | 路径 | 职责 |
|------|------|------|
| `MainWindow` | `src/ui/main_window.py` | 主窗口 / 侧边栏 / 页面路由 |
| `HomePage` | `src/ui/home_page.py` | 首页 Dashboard |
| `ChapterPage` | `src/ui/chapter_page.py` | 章节列表 + 答题入口 |
| `QuizPage` | `src/ui/quiz_page.py` | 答题界面 |
| `WrongPage` | `src/ui/wrong_page.py` | 错题本 |
| `ExamPage` | `src/ui/exam_page.py` | 模拟考试（占位） |
| `ImportPage` | `src/ui/import_page.py` | 题库导入 |
