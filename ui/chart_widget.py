# Nama : Muhammad Rendi Maulana
# NIM  : F1D02310081

from PySide6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import pandas as pd


CHART_TYPES = [
    "Bar : Penjualan per Kategori",
    "Pie : Distribusi Metode Bayar",
    "Line : Tren Penjualan Harian",
    "Scatter : Harga vs Rating",
    "Bar : Pendapatan per Cabang",
    "Histogram : Distribusi Rating",
]


class ChartWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._df = pd.DataFrame()
        self._chart_type = CHART_TYPES[0]

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.figure = Figure(figsize=(6, 4), tight_layout=True)
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

    def set_data(self, df: pd.DataFrame):
        self._df = df
        self._draw()

    def set_chart_type(self, chart_type: str):
        self._chart_type = chart_type
        self._draw()

    def get_figure(self) -> Figure:
        return self.figure

    def _draw(self):
        self.figure.clear()
        ax = self.figure.add_subplot(111)

        if self._df.empty:
            ax.text(0.5, 0.5, "Tidak ada data", ha="center", va="center")
            self.canvas.draw()
            return

        ct = self._chart_type

        if ct == CHART_TYPES[0]:
            data = self._df.groupby("Product line")["Sales"].sum().sort_values(ascending=False)
            bars = ax.bar(data.index, data.values, color="#4C72B0", edgecolor="white", linewidth=0.5)
            ax.set_title("Total Penjualan per Kategori Produk", fontweight="bold")
            ax.set_xlabel("Kategori")
            ax.set_ylabel("Sales ($)")
            ax.tick_params(axis="x", rotation=30)
            for bar in bars:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 50,
                    f"${bar.get_height():,.0f}",
                    ha="center", va="bottom", fontsize=7
                )

        elif ct == CHART_TYPES[1]:
            data = self._df["Payment"].value_counts()
            ax.pie(
                data.values, labels=data.index, autopct="%1.1f%%",
                startangle=90, colors=["#4C72B0", "#DD8452", "#55A868"]
            )
            ax.set_title("Distribusi Metode Pembayaran", fontweight="bold")

        elif ct == CHART_TYPES[2]:
            data = self._df.groupby("Date")["Sales"].sum().sort_index()
            ax.plot(data.index, data.values, color="#4C72B0", linewidth=1.5, marker="o", markersize=3)
            ax.fill_between(data.index, data.values, alpha=0.15, color="#4C72B0")
            ax.set_title("Tren Total Penjualan Harian", fontweight="bold")
            ax.set_xlabel("Tanggal")
            ax.set_ylabel("Sales ($)")
            ax.tick_params(axis="x", rotation=30)

        elif ct == CHART_TYPES[3]:
            ax.scatter(
                self._df["Unit price"], self._df["Rating"],
                alpha=0.5, color="#DD8452", edgecolors="none", s=30
            )
            ax.set_title("Harga Satuan vs Rating Pelanggan", fontweight="bold")
            ax.set_xlabel("Harga Satuan ($)")
            ax.set_ylabel("Rating")

        elif ct == CHART_TYPES[4]:
            data = self._df.groupby("Branch")["gross income"].sum()
            bars = ax.bar(data.index, data.values, color=["#4C72B0", "#DD8452", "#55A868"], edgecolor="white")
            ax.set_title("Gross Income per Cabang", fontweight="bold")
            ax.set_xlabel("Cabang")
            ax.set_ylabel("Gross Income ($)")
            for bar in bars:
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 1,
                    f"${bar.get_height():,.0f}",
                    ha="center", va="bottom", fontsize=9
                )

        elif ct == CHART_TYPES[5]:
            ax.hist(self._df["Rating"], bins=20, color="#55A868", edgecolor="white", linewidth=0.5)
            ax.set_title("Distribusi Rating Pelanggan", fontweight="bold")
            ax.set_xlabel("Rating")
            ax.set_ylabel("Frekuensi")

        self.figure.tight_layout()
        self.canvas.draw()