# 编码规范（Coding Standards）

**版本：** v1.0
**创建日期：** 2026-06-07

---

## 一、文件与命名规范

### 文件命名
- 全部使用小写 + 下划线：`quiz_engine.py`、`main_window.py`
- 页面文件统一加 `_page` 后缀：`home_page.py`
- 工具类加 `_utils` 或 `helpers`：`helpers.py`

### 类命名
- 使用大驼峰（PascalCase）：`QuizEngine`、`MainWindow`
- 页面类统一加 `Page` 后缀：`HomePage`、`QuizPage`

### 函数和变量命名
- 使用小写下划线（snake_case）：`load_questions()`、`is_correct`
- 布尔变量以 `is_` 或 `has_` 开头：`is_locked`、`has_answered`
- 常量全大写：`MASTERY_THRESHOLD = 3`

---

## 二、注释规范

### 文件头注释（每个文件必须有）
```python
"""
文件名：quiz_engine.py
功能说明：答题逻辑核心模块，处理出题、判题、进度计算
创建日期：2026-06-07
"""
```

### 函数注释
```python
def calculate_correct_rate(chapter_id: int) -> float:
    """
    计算指定章节的答题正确率
    
    参数：
        chapter_id: 章节 ID
    返回：
        float: 正确率（0.0 ~ 1.0）
    """
```

### 关键逻辑注释
- 复杂算法前加一行说明
- 数据库 SQL 语句前加注释说明用途
- 不需要给每行代码加注释，只注释"为什么"而非"是什么"

---

## 三、代码结构规范

### 每个模块的标准结构
```python
# 1. 标准库导入
import os
import datetime

# 2. 第三方库导入
from PyQt6.QtWidgets import QWidget

# 3. 本项目导入
from src.core.database import Database

# 4. 常量定义
SOME_CONSTANT = 42

# 5. 类定义
class MyClass:
    pass

# 6. 独立函数（如有）
def helper_function():
    pass
```

### 数据库操作规范
- 所有数据库操作集中在 `src/core/database.py`，其他模块不直接操作 DB
- 使用参数化查询，禁止字符串拼接 SQL（防注入）：
  ```python
  # ✅ 正确
  cursor.execute("SELECT * FROM questions WHERE id = ?", (question_id,))
  
  # ❌ 错误
  cursor.execute(f"SELECT * FROM questions WHERE id = {question_id}")
  ```

---

## 四、错误处理规范

- 所有文件操作必须用 `try/except` 包裹
- 向用户展示的错误信息用中文
- 程序内部错误打印到控制台（开发阶段）

```python
try:
    result = importer.parse_excel(file_path)
except FileNotFoundError:
    self.show_error("找不到文件，请确认文件路径是否正确")
except Exception as e:
    self.show_error(f"导入失败，请检查文件格式是否符合模板要求")
    print(f"[DEBUG] Import error: {e}")  # 开发阶段保留
```

---

## 五、UI 代码规范

- 样式统一写在 `assets/styles/main.qss`，不在 Python 代码中硬编码颜色
- 例外：动态颜色（如答对/答错的即时反馈）可在代码中设置
- 每个页面类独立一个文件，不允许在一个文件里塞多个页面
- 信号（Signal）连接统一在 `__init__` 方法末尾进行

---

## 六、Git 提交规范（备用）

如果未来使用版本控制，提交信息格式：
```
类型: 简短描述

例：
feat: 完成章节列表页面
fix: 修复导入Excel时编码错误
style: 调整答题页面间距
docs: 更新开发日志
```
