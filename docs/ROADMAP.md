# MedPilot AI — 开发路线图

**版本：** V2.0
**更新：** 2026-07-19

---

## Sprint 1 — 基础框架

```
✅ Python + PyQt6 项目骨架
✅ 数据库设计（SQLite）
✅ 题库导入（1262 题）
✅ 5 页面占位 + 侧边栏导航
✅ GlassCard + DonutChart + GradientBackground
✅ Theme 系统（Colors / Fonts / Dimens / QSS）
```

## Sprint 2 — 核心功能

```
✅ Dashboard V2（Hero + AI Score + Countdown + Today Study）
✅ 闯关答题（题干 + 选项判题 + 解析 + 导航）
✅ 章节解锁（首章默认，后续 ≥60% 解锁）
✅ 错题本 + 间隔重复（1→3→7→14 天）
✅ MissionCard 今日任务卡片
✅ Quiz V2 布局重构（Question Card + 四按钮底栏）
✅ Quiz V3 交互提升（选项高亮 + 缩放动画 + 收藏切换 + 实时正确率）
✅ AppButton 统一按钮组件
✅ AppIcons 统一图标系统
✅ AI Side Panel（知识点/易错率/AI提示/相关章节/相似题）
✅ AI Page（学习计划/AI分析/AI问答）
✅ Learning Center V2（今日推荐/全部科目/最近学习）
✅ Navigation V1（7 项统一导航）
```

## Sprint 3 — AI 增强

```
🚧 AI 分析引擎设计
⬜ 弱项识别与推荐
⬜ 智能错题分析
⬜ AI 问答集成
⬜ 学习报告生成
```

## Sprint 4 — 完善与发布

```
✅ UI Foundation（Loading / Toast / EmptyState / ConfirmDialog / PageTransition）
✅ Design System V1（Spacing / Radius / Shadow / Size / Duration）
✅ AI 解析卡片 7 段式布局（✔为什么选X / ❌为什么错 / 📌考点总结 / 🧠记忆口诀）
✅ PageTransition 集成（ChapterPage 列表↔答题 + QuizPage 题间切换）
⬜ 数据中心（Analytics Page）
⬜ 设置页面
⬜ 模拟考试完整流程
⬜ 全局动画与过渡
⬜ 性能优化
⬜ 打包发布（PyInstaller）
```

---

## 组件清单

```
widgets/
├── app_button.py          ✅ 统一按钮
├── glass_card.py           ✅ 毛玻璃卡片
├── donut_chart.py          ✅ 环形图
├── gradient_bg.py          ✅ 渐变背景
├── ai_score_card.py        ✅ AI 评分
├── ai_side_panel.py        ✅ AI 侧面板
├── ai_advice_card.py       ✅ AI 建议卡片
├── mission_card.py         ✅ 今日任务
├── progress_card.py        ✅ 进度卡片
├── subject_progress_card.py ✅ 科目进度
├── recent_card.py          ✅ 最近学习
├── hero_card.py            ✅ Hero 原型
├── glass_card_v2.py        ✅ Glass V2 原型
│
│  # Phase 4 — UI Foundation
├── loading.py              ✅ 统一 Loading Spinner
├── toast.py                ✅ Toast 消息提示
├── empty_state.py          ✅ 空状态占位
├── confirm_dialog.py       ✅ 确认对话框
├── page_transition.py      ✅ 页面切换动画
│
└── base/
    ├── card.py             ✅ BaseCard 基座
    ├── button.py           ✅ BaseButton
    └── base_card.py        ✅ BaseCard V1
```
