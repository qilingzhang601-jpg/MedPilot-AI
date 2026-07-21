# Sprint 2 — Architecture Refactor

**日期：** 2026-07-20 ~ 2026-07-21
**目标：** 控制项目规模，消除重复代码，建立可维护的模块化架构

---

## Added

| 组件 | 路径 | 用途 |
|------|------|------|
| `QuestionCard` | `quiz/widgets/question_card.py` | 题干展示卡片 |
| `OptionButton` | `quiz/widgets/option_button.py` | 5状态选项按钮 + scale动画 |
| `ExplanationCard` | `quiz/widgets/explanation_card.py` | AI解析7段卡片 |
| `QuizBottomBar` | `quiz/widgets/quiz_bottom_bar.py` | 底部导航栏（上一题/收藏/解析/下一题/正确率） |
| `ProgressHeader` | `quiz/widgets/progress_header.py` | 顶部进度栏（返回/章节名/题号/进度条） |
| `ResultCard` | `quiz/widgets/result_card.py` | 答题完成结果卡片 |
| `HeroBanner` | `widgets/hero_banner.py` | 统一页面 Hero（问候 + 标题 + 右侧挂件） |
| `StatCard` | `widgets/stat_card.py` | 统计卡片（icon + label + value + accent） |
| `SectionTitle` | `widgets/section_title.py` | 节标题（icon + 文字） |

## Changed

| 文件 | 变更 |
|------|------|
| `quiz_page.py` | Controller 化：从 1004行 减至 268行，UI 全部委托给 quiz/widgets/ |
| `home_page.py` | 327→159行：HeroBanner + StatCard + SectionTitle 替代私有方法 |
| `analytics_page.py` | 336→120行：HeroBanner + StatCard + SectionTitle 替代私有方法 |
| `chapter_page.py` | 520→493行：SectionTitle 替代 `_build_section_title()` |
| `widgets/__init__.py` | 新增 HeroBanner / StatCard / SectionTitle / AnalyticsBarChart 导出 |

## Fixed

| 问题 | 解决 |
|------|------|
| quiz_page.py 1004行单体文件 | 拆分为 7 文件（max 268行） |
| `_build_hero()` 在 home + analytics 各一份 | 统一为 HeroBanner |
| `_build_info_card()` / `_build_stat_card()` 两份实现 | 统一为 StatCard |
| `_build_section_title()` 在 analytics + chapter 各一份 | 统一为 SectionTitle |

## Refactor

| 重构 | 说明 |
|------|------|
| quiz 模块拆分 | `quiz/quiz_page.py`(控制器) + 6个 `quiz/widgets/*.py` |
| 通用组件提取 | HeroBanner / StatCard / SectionTitle 三个复用组件 |
| 导入路径迁移 | `src.ui.quiz_page` → `src.ui.quiz` |
| 旧文件清理 | 删除旧 `src/ui/quiz_page.py` (1004行) |

## Technical Debt

| 债项 | 严重度 | 说明 |
|------|--------|------|
| theme.py 仍为 664行 | 🟡 中 | P1 拆分为 colors/fonts/dimens/qss |
| chapter_page.py 仍为 493行 | 🟡 中 | P2 拆出 chapter_card.py |
| confirm_dialog.py 392行 | 🟢 低 | P2 拆出 overlay.py |
| 旧 analytics_chart.py 仍在 widgets/ | 🟢 低 | 待迁移到 analytics/widgets/ |

## Next Sprint

- **P1** — theme.py 拆分 (colors / fonts / dimens / qss)
- **P2** — chapter_page 拆分 + confirm_dialog overlay 独立
- **P3** — Repository 层 (src/data/)
- **P4** — Core 基础设施 (config / logger / events / cache)
