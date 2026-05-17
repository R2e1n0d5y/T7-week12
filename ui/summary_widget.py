# Nama : Muhammad Rendi Maulana
# NIM  : F1D02310081

from PySide6.QtWidgets import (
    QWidget, QGridLayout, QLabel, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class SummaryCard(QFrame):
    def __init__(self, title: str, value: str, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setObjectName("SummaryCard")

        layout = QGridLayout(self)

        lbl_title = QLabel(title)
        lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font_title = QFont()
        font_title.setPointSize(9)
        lbl_title.setFont(font_title)

        self.lbl_value = QLabel(value)
        self.lbl_value.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font_val = QFont()
        font_val.setPointSize(13)
        font_val.setBold(True)
        self.lbl_value.setFont(font_val)

        layout.addWidget(lbl_title, 0, 0)
        layout.addWidget(self.lbl_value, 1, 0)

    def update_value(self, value: str):
        self.lbl_value.setText(value)


class SummaryWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._layout = QGridLayout(self)
        self._cards: dict[str, SummaryCard] = {}

    def set_summary(self, summary: dict):
        # Bersihkan layout lama
        while self._layout.count():
            item = self._layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self._cards.clear()

        col_count = 6
        for i, (title, value) in enumerate(summary.items()):
            card = SummaryCard(title, str(value))
            self._cards[title] = card
            row = i // col_count
            col = i % col_count
            self._layout.addWidget(card, row, col)