# Changelog

**项目：** MedPilot（考研备战助手）
**说明：** 每日变更记录。

---

## 2026-07-20 — Phase 4-5 UI Foundation + Quiz V3

### Added
- `src/ui/widgets/loading.py` — 统一 Loading Spinner（small/medium/large，QPainter 圆弧旋转）
- `src/ui/widgets/toast.py` — Toast 消息提示（success/warning/error/info，右下角弹出，3s 自动消失，淡入淡出动画）
- `src/ui/widgets/empty_state.py` — 空状态占位组件（icon + title + description + action button）
- `src/ui/widgets/confirm_dialog.py` — 确认对话框（normal/danger 两种模式，半透明遮罩）
- `src/ui/widgets/page_transition.py` — 页面切换动画（fade/slide_left/slide_right，截图叠加 + QPropertyAnimation）
- `src/ui/design_system.py` — Design System V1（Spacing / Radius / Shadow / Size / Duration 五大系统）
- `src/ui/widgets/ai_advice_card.py` — AI 建议卡片（Dashboard V3 用）
- `src/ui/widgets/progress_card.py` — 进度卡片（Dashboard V3 用）
- `src/ui/widgets/recent_card.py` — 最近学习卡片（Dashboard V3 用）
- `src/ui/widgets/subject_progress_card.py` — 科目进度卡片（Dashboard V3 用）
- Quiz V3.1: 答题选项高亮系统（✅绿色/❌红色/✓正确/灰 dimmed + 前导图标）
- Quiz V3.1: 答案缩放动画（150ms OutQuad 1.0→1.02→1.0）
- Quiz V3.1: 收藏按钮视觉切换（☆ ghost ↔ ★ primary）+ Toast 反馈
- Quiz V3.1: AI 解析卡片 7 段式布局（🤖头部 / ✔为什么选X / ❌A错 / ❌C错 / 📌考点 / 🧠口诀）
- Quiz V3.1: 底部实时正确率显示
- ChapterPage: PageTransition 集成（列表↔答题 slide_left/slide_right）

### Changed
- `src/ui/quiz_page.py` — V2 → V3 重写：选项高亮 + 收藏 + AI解析卡片 + 缩放动画 + 正确率
- `src/ui/chapter_page.py` — 集成 PageTransition 动画
- `src/ui/widgets/__init__.py` — 新增 9 个组件导出
- `docs/ROADMAP.md` — Sprint 2/4 更新完成项
- `docs/CHANGELOG.md` — 新增 2026-07-20 记录

### Fixed
- 无

---

## 2026-07-18 — Medical Glass V2 Day 1

### 新增
- `ThemeColors` 新增 20 个 V2 Design Tokens（Gray 50~900, AI Blue/Indigo/Purple, Surface, Glass, Divider）
- `src/ui/widgets/base/base_card.py` — BaseCard 布局基座（Header/Body/Footer）
- `src/ui/widgets/glass_card_v2.py` — GlassCard V2 原型
- `src/ui/widgets/hero_card.py` — HeroCard 原型
- `docs/DESIGN_SYSTEM.md` — 设计系统文档
- `docs/UI_COMPONENTS.md` — 组件文档
- `docs/ROADMAP.md` — Day 1~30 路线图
- `docs/CHANGELOG.md` — 本文件

### 修改
- `src/ui/main_window.py` — 侧边栏升级：品牌区（MedPilot Logo）、导航圆角按钮、用户信息区
- `src/ui/theme.py` — 新增 V2 Design Tokens（保留所有旧变量）

### 数据库
- 新增 `review_schedule` 相关查询方法
- 新增 `ReviewEngine` 间隔重复引擎
- `WrongPage` 重写为完整错题本

---

## 2026-07-17 — Phase 4 完成

### 新增
- `src/ui/quiz_page.py` — 答题界面（题干+选项+判题+解析+导航+结果）
- `src/ui/chapter_page.py` — 章节列表+解锁机制+内嵌答题
- `src/ui/widgets/glass_card.py` — GlassCard 毛玻璃卡片
- `src/ui/widgets/donut_chart.py` — DonutChart 环形图
- `src/ui/widgets/gradient_bg.py` — 渐变背景
- `src/ui/theme.py` — 集中化主题模块（Colors/Dimens/Fonts/Shadow/QSS）

### 修改
- `src/ui/home_page.py` — 全面视觉翻新
- `src/ui/main_window.py` — 侧边栏+导航系统

### 数据库
- 1262 道题目（呼吸系统 5 + 内分泌 71 + 外科精题 1186）

---

## 2026-07-15~16 — Phase 3 完成

- 题库导入功能（Excel/PDF）
- 数据库建表 + 预填数据
- 导入工具脚本（JSON→DB, medicine.db 迁移）

---

## 2026-06-07~10 — Phase 0~2

- 项目初始化
- PyQt6 框架搭建
- 数据库设计（subjects/chapters/questions/answer_records/review_schedule）
- 5 页面占位符 + 侧边栏导航
