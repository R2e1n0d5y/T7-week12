# Nama : Muhammad Rendi Maulana
# NIM  : F1D02310081

import os
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QComboBox, QPushButton,
    QLabel, QGroupBox, QSplitter, QFileDialog, QMessageBox,
    QHeaderView, QStatusBar
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from core.data_loader import (
    load_data, get_filter_options, filter_data, compute_summary
)
from ui.chart_widget import ChartWidget, CHART_TYPES
from ui.summary_widget import SummaryWidget

import pandas as pd

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Supermarket Sales Dashboard")
        self.resize(1200, 750)

        # Load data
        self._df_full = load_data()
        self._df_filtered = self._df_full.copy()
        self._active_filters: dict = {}

        # Setup UI
        self._build_ui()
        self._populate_filters()
        self._refresh()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setSpacing(8)

        header = QLabel("📊  Supermarket Sales Dashboard")
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        header.setFont(font)
        root.addWidget(header)

        filter_group = QGroupBox("Filter")
        filter_layout = QHBoxLayout(filter_group)

        self._filter_combos: dict[str, QComboBox] = {}
        for col in ["Branch", "City", "Customer type", "Gender", "Product line", "Payment"]:
            lbl = QLabel(f"{col}:")
            cb = QComboBox()
            cb.setMinimumWidth(110)
            cb.currentTextChanged.connect(self._on_filter_changed)
            self._filter_combos[col] = cb
            filter_layout.addWidget(lbl)
            filter_layout.addWidget(cb)

        filter_layout.addStretch()

        btn_refresh = QPushButton("🔄 Refresh")
        btn_refresh.clicked.connect(self._refresh)
        filter_layout.addWidget(btn_refresh)

        root.addWidget(filter_group)

        summary_group = QGroupBox("Ringkasan")
        summary_layout = QVBoxLayout(summary_group)
        self.summary_widget = SummaryWidget()
        summary_layout.addWidget(self.summary_widget)
        root.addWidget(summary_group)

        splitter = QSplitter(Qt.Orientation.Horizontal)

        table_group = QGroupBox("Data Mentah")
        table_layout = QVBoxLayout(table_group)
        self.table = QTableWidget()
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        table_layout.addWidget(self.table)
        splitter.addWidget(table_group)

        cg1 = QGroupBox("Chart 1")
        cl1 = QVBoxLayout(cg1)
        self.chart_combo1 = QComboBox()
        self.chart_combo1.addItems(CHART_TYPES)
        self.chart_combo1.currentTextChanged.connect(self._on_chart1_changed)
        self.chart_widget1 = ChartWidget()
        btn_export1 = QPushButton("💾 Export Chart 1 ke PNG")
        btn_export1.clicked.connect(lambda: self._export_chart(self.chart_widget1, "chart1"))
        cl1.addWidget(self.chart_combo1)
        cl1.addWidget(self.chart_widget1, stretch=1)
        cl1.addWidget(btn_export1)
        splitter.addWidget(cg1)

        cg2 = QGroupBox("Chart 2")
        cl2 = QVBoxLayout(cg2)
        self.chart_combo2 = QComboBox()
        self.chart_combo2.addItems(CHART_TYPES)
        self.chart_combo2.setCurrentIndex(2)
        self.chart_combo2.currentTextChanged.connect(self._on_chart2_changed)
        self.chart_widget2 = ChartWidget()
        btn_export2 = QPushButton("💾 Export Chart 2 ke PNG")
        btn_export2.clicked.connect(lambda: self._export_chart(self.chart_widget2, "chart2"))
        cl2.addWidget(self.chart_combo2)
        cl2.addWidget(self.chart_widget2, stretch=1)
        cl2.addWidget(btn_export2)
        splitter.addWidget(cg2)

        splitter.setSizes([240, 480, 480])

        root.addWidget(splitter, stretch=1)

        self.status = QStatusBar()
        self.setStatusBar(self.status)

    def _populate_filters(self):
        options = get_filter_options(self._df_full)
        for col, values in options.items():
            cb = self._filter_combos[col]
            cb.blockSignals(True)
            cb.clear()
            cb.addItems(values)
            cb.blockSignals(False)

    def _refresh(self):
        active = {col: cb.currentText() for col, cb in self._filter_combos.items()}
        self._df_filtered = filter_data(self._df_full, active)

        self._update_table()
        self._update_summary()
        self._update_charts()

        n = len(self._df_filtered)
        self.status.showMessage(f"Menampilkan {n} dari {len(self._df_full)} baris data.")

    def _on_filter_changed(self):
        self._refresh()

    def _on_chart1_changed(self, chart_type: str):
        self.chart_widget1.set_chart_type(chart_type)

    def _on_chart2_changed(self, chart_type: str):
        self.chart_widget2.set_chart_type(chart_type)

    def _update_table(self):
        df = self._df_filtered
        display_cols = [
            "Invoice ID", "Branch", "City", "Customer type",
            "Gender", "Product line", "Unit price", "Quantity",
            "Sales", "Date", "Payment", "Rating"
        ]
        cols = [c for c in display_cols if c in df.columns]
        self.table.setRowCount(len(df))
        self.table.setColumnCount(len(cols))
        self.table.setHorizontalHeaderLabels(cols)

        for row_idx, (_, row) in enumerate(df[cols].iterrows()):
            for col_idx, val in enumerate(row):
                if isinstance(val, float):
                    text = f"{val:.2f}"
                elif hasattr(val, "strftime"):
                    text = val.strftime("%Y-%m-%d")
                else:
                    text = str(val)
                item = QTableWidgetItem(text)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row_idx, col_idx, item)

    def _update_summary(self):
        summary = compute_summary(self._df_filtered)
        self.summary_widget.set_summary(summary)

    def _update_charts(self):
        self.chart_widget1.set_data(self._df_filtered)
        self.chart_widget1.set_chart_type(self.chart_combo1.currentText())
        self.chart_widget2.set_data(self._df_filtered)
        self.chart_widget2.set_chart_type(self.chart_combo2.currentText())

    def _export_chart(self, chart_widget: ChartWidget, default_name: str):
        path, _ = QFileDialog.getSaveFileName(
            self, "Simpan Chart sebagai PNG",
            f"{default_name}.png",
            "PNG Files (*.png)"
        )
        if path:
            chart_widget.get_figure().savefig(path, dpi=150, bbox_inches="tight")
            QMessageBox.information(self, "Berhasil", f"Chart disimpan ke:\n{path}")