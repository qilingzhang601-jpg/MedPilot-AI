"""
文件名：analytics_chart.py
功能说明：AnalyticsBarChart — 7日学习趋势柱状图（QPainter 纯绘制）
创建日期：2026-07-20

用法：
    chart = AnalyticsBarChart()
    chart.set_data([
        {"label": "07/14", "value": 45, "target": 60},
        ...
    ])
"""

from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QPen, QColor, QFont, QPainterPath
from PyQt6.QtCore import Qt, QRectF

from src.ui.theme import ThemeColors, ThemeFonts


class AnalyticsBarChart(QWidget):
    """
    7 日柱状图 — 纯 QPainter 绘制。

    每根柱子：
        - 灰色背景条（目标线）
        - 彩色前景条（实际值）
        - 底部日期标签
        - 顶部数值标签
    """

    _BAR_WIDTH = 40
    _BAR_GAP = 32
    _BASE_Y_MARGIN = 52      # 底部留给标签
    _TOP_Y_MARGIN = 28       # 顶部留给数值
    _MIN_HEIGHT = 200

    def __init__(self, parent=None):
        super().__init__(parent)
        self._data: list[dict] = []
        self._max_value = 120       # Y轴最大值（分钟）
        self._target_line = 60      # 目标线
        self.setMinimumHeight(self._MIN_HEIGHT)
        self.setStyleSheet("background: transparent;")

    # ═══════════════════════════════════════════════════════
    # API
    # ═══════════════════════════════════════════════════════

    def set_data(self, data: list[dict]):
        """
        设置图表数据。

        参数：
            data: [{"label": "07/14", "value": 45}, ...]
        """
        self._data = data
        if data:
            vals = [d["value"] for d in data]
            self._max_value = max(max(vals) * 1.3, self._target_line * 1.3)
        self.update()

    def set_target(self, minutes: int):
        """设置目标线（分钟）"""
        self._target_line = minutes
        self.update()

    # ═══════════════════════════════════════════════════════
    # 绘制
    # ═══════════════════════════════════════════════════════

    def paintEvent(self, event):
        if not self._data:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()
        chart_h = h - self._BASE_Y_MARGIN - self._TOP_Y_MARGIN
        n = len(self._data)

        # 计算 X 偏移，居中
        total_width = n * (self._BAR_WIDTH + self._BAR_GAP) - self._BAR_GAP
        start_x = (w - total_width) // 2 + self._BAR_GAP // 2

        # ── 目标线 ─────────────────────────────────
        if self._target_line > 0:
            target_y = self._TOP_Y_MARGIN + chart_h * (1 - self._target_line / self._max_value)
            pen = QPen(QColor(ThemeColors.ERROR), 1)
            pen.setStyle(Qt.PenStyle.DashLine)
            painter.setPen(pen)
            painter.drawLine(
                int(start_x - 10), int(target_y),
                int(start_x + total_width + 10), int(target_y),
            )
            # 目标标签
            painter.setPen(QColor(ThemeColors.ERROR))
            font = QFont(ThemeFonts.FAMILY.split(",")[0].strip('"'), 9)
            painter.setFont(font)
            painter.drawText(
                int(start_x + total_width + 2), int(target_y + 4),
                f"目标 {self._target_line}min"
            )

        # ── 柱子 ───────────────────────────────────
        for i, d in enumerate(self._data):
            x = start_x + i * (self._BAR_WIDTH + self._BAR_GAP)
            bar_height = chart_h * (d["value"] / self._max_value)
            y = self._TOP_Y_MARGIN + chart_h - bar_height

            # 灰色底柱（目标高度）
            bg_h = chart_h * (self._target_line / self._max_value)
            bg_y = self._TOP_Y_MARGIN + chart_h - bg_h
            bg_rect = QRectF(x, bg_y, self._BAR_WIDTH, bg_h)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(0, 0, 0, 15))
            painter.drawRoundedRect(bg_rect, 6, 6)

            # 彩色前景柱
            fg_color = QColor(ThemeColors.PRIMARY)
            if d["value"] < self._target_line * 0.5:
                fg_color = QColor(ThemeColors.ERROR)
            elif d["value"] < self._target_line:
                fg_color = QColor(ThemeColors.WARNING)

            fg_rect = QRectF(x, y, self._BAR_WIDTH, bar_height)
            painter.setBrush(fg_color)
            painter.drawRoundedRect(fg_rect, 6, 6)

            # 顶部数值
            font = QFont(ThemeFonts.FAMILY.split(",")[0].strip('"'), 10)
            font.setBold(True)
            painter.setFont(font)
            painter.setPen(QColor(ThemeColors.TEXT_PRIMARY))
            painter.drawText(
                int(x - 4), int(y - 8),
                int(self._BAR_WIDTH + 8), 20,
                Qt.AlignmentFlag.AlignCenter,
                f"{d['value']}min"
            )

            # 底部标签
            font = QFont(ThemeFonts.FAMILY.split(",")[0].strip('"'), 10)
            font.setBold(False)
            painter.setFont(font)
            painter.setPen(QColor(ThemeColors.TEXT_HINT))
            painter.drawText(
                int(x - 4), int(h - self._BASE_Y_MARGIN + 12),
                int(self._BAR_WIDTH + 8), 20,
                Qt.AlignmentFlag.AlignCenter,
                d["label"]
            )

        painter.end()

    def sizeHint(self):
        n = max(len(self._data), 1)
        w = n * (self._BAR_WIDTH + self._BAR_GAP) + 60
        return self.minimumSize().expandedTo(
            self.__class__(self.parent()).minimumSizeHint()
        )
