import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMainWindow, QTableWidgetItem, QApplication


class PengajuanCuti(QMainWindow):
    def __init__(self):
        super().__init__()

        ui_path = os.path.join(os.path.dirname(__file__), "Pengajuan Cuti.ui")
        uic.loadUi(ui_path, self)

        self.setup_table()
        self.load_dummy_data()

    def setup_table(self):
        self.tableWidget.setColumnCount(7)
        self.tableWidget.setHorizontalHeaderLabels([
            "No Pengajuan",
            "Jenis Cuti",
            "Tanggal Mulai",
            "Tanggal Selesai",
            "Durasi",
            "Keterangan",
            "Aksi"
        ])
        self.tableWidget.horizontalHeader().setStretchLastSection(True)

    def load_dummy_data(self):
        data = [
            ("001", "Cuti Tahunan", "2026-01-10", "2026-01-12", "3 Hari", "Liburan", "Menunggu"),
            ("002", "Cuti Sakit", "2026-01-15", "2026-01-16", "2 Hari", "Demam", "Disetujui"),
        ]

        self.tableWidget.setRowCount(len(data))

        for row, row_data in enumerate(data):
            for col, value in enumerate(row_data):
                self.tableWidget.setItem(row, col, QTableWidgetItem(value))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PengajuanCuti()
    window.show()
    sys.exit(app.exec_())
