import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem
from PyQt5.QtCore import QDate


class RiwayatAbsensi(QMainWindow):
    def __init__(self):
        super().__init__()

        ui_path = os.path.join(os.path.dirname(__file__), "Riwayat Absensi.ui")
        uic.loadUi(ui_path, self)

        self.setup_filter()
        self.setup_table()
        self.load_dummy_data()

        self.pushButton_8.clicked.connect(self.filter_data)
        self.pushButton_9.clicked.connect(self.reset_filter)

    # ================= FILTER =================
    def setup_filter(self):
        self.dateEdit.setDate(QDate.currentDate())

        self.comboBox.clear()
        self.comboBox.addItems([
            "Semua Status",
            "Hadir",
            "Terlambat",
            "Izin",
            "Sakit"
        ])

    # ================= TABLE =================
    def setup_table(self):
        self.tableWidget.setColumnCount(7)
        self.tableWidget.setHorizontalHeaderLabels([
            "No",
            "Tanggal",
            "Hari",
            "Jam Masuk",
            "Jam Keluar",
            "Durasi",
            "Keterangan"
        ])
        self.tableWidget.horizontalHeader().setStretchLastSection(True)

    def load_dummy_data(self):
        self.data_absensi = [
            ("1", "2026-01-10", "Senin", "08:00", "17:00", "9 Jam", "Hadir"),
            ("2", "2026-01-11", "Selasa", "08:10", "17:00", "8 Jam 50 Menit", "Terlambat"),
            ("3", "2026-01-12", "Rabu", "-", "-", "-", "Izin"),
            ("4", "2026-01-13", "Kamis", "-", "-", "-", "Sakit"),
        ]

        self.tampilkan_data(self.data_absensi)

    def tampilkan_data(self, data):
        self.tableWidget.setRowCount(len(data))

        for row, row_data in enumerate(data):
            for col, value in enumerate(row_data):
                self.tableWidget.setItem(row, col, QTableWidgetItem(value))

    # ================= ACTION =================
    def filter_data(self):
        status = self.comboBox.currentText()

        if status == "Semua Status":
            self.tampilkan_data(self.data_absensi)
        else:
            filtered = [d for d in self.data_absensi if d[6] == status]
            self.tampilkan_data(filtered)

    def reset_filter(self):
        self.comboBox.setCurrentIndex(0)
        self.dateEdit.setDate(QDate.currentDate())
        self.tampilkan_data(self.data_absensi)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RiwayatAbsensi()
    window.show()
    sys.exit(app.exec_())
