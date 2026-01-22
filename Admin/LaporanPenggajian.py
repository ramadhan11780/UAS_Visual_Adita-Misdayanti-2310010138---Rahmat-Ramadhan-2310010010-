import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import (
    QMainWindow, QApplication, QMessageBox,
    QTableWidgetItem, QPushButton
)
from PyQt5.QtCore import Qt, QDate


class LaporanPenggajianWindow(QMainWindow):
    def __init__(self, user_data, dashboard_admin=None):
        super().__init__()

        # === LOAD UI ===
        ui_file = self.find_ui_file("Laporan Penggajian.ui")
        if ui_file:
            uic.loadUi(ui_file, self)
        else:
            raise FileNotFoundError("File 'Laporan Penggajian.ui' tidak ditemukan")

        self.user_data = user_data
        self.dashboard_admin = dashboard_admin

        self.setupUI()
        self.connectButtons()
        self.loadPenggajianData()

    # ================= UTIL =================

    def find_ui_file(self, filename):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        parent_dir = os.path.dirname(current_dir)

        search_paths = [
            current_dir,
            parent_dir,
            os.path.join(parent_dir, "Admin"),
            os.getcwd(),
            os.path.join(os.getcwd(), "Admin"),
        ]

        for path in search_paths:
            ui_path = os.path.join(path, filename)
            if os.path.exists(ui_path):
                print(f"✓ UI ditemukan: {ui_path}")
                return ui_path

        print(f"✗ UI {filename} tidak ditemukan")
        return None

    # ================= UI SETUP =================

    def setupUI(self):
        self.setWindowTitle("Laporan Penggajian")

        # Info admin
        if hasattr(self, "label_3"):
            self.label_3.setText(self.user_data.get("nama", "Admin HR"))
        if hasattr(self, "label_4"):
            self.label_4.setText(self.user_data.get("level", "Super Admin"))

        # Setup tabel
        if hasattr(self, "tableWidget"):
            self.setupTable()

    def setupTable(self):
        headers = [
            "ID",
            "Nama Pegawai",
            "Jabatan",
            "Periode",
            "Gaji Pokok",
            "Tunjangan",
            "Gaji Bersih",
            "Aksi"
        ]
        self.tableWidget.setColumnCount(len(headers))
        self.tableWidget.setHorizontalHeaderLabels(headers)

        self.tableWidget.setColumnWidth(0, 60)
        self.tableWidget.setColumnWidth(1, 160)
        self.tableWidget.setColumnWidth(2, 120)
        self.tableWidget.setColumnWidth(3, 100)
        self.tableWidget.setColumnWidth(4, 120)
        self.tableWidget.setColumnWidth(5, 140)
        self.tableWidget.setColumnWidth(6, 120)
        self.tableWidget.setColumnWidth(7, 100)

    # ================= BUTTON =================

    def connectButtons(self):
        # Sidebar
        if hasattr(self, "pushButton_16"):
            self.pushButton_16.clicked.connect(self.goToDashboard)
        if hasattr(self, "pushButton_17"):
            self.pushButton_17.clicked.connect(self.goToPegawai)
        if hasattr(self, "pushButton_18"):
            self.pushButton_18.clicked.connect(self.goToAbsensi)
        if hasattr(self, "pushButton_19"):
            self.pushButton_19.clicked.connect(self.goToPenggajian)

        # Header buttons
        if hasattr(self, "pushButton"):
            self.pushButton.clicked.connect(self.cetakLaporan)
        if hasattr(self, "pushButton_2"):
            self.pushButton_2.clicked.connect(self.inputGajiBaru)

        print("✓ Semua tombol Penggajian terhubung")

    # ================= DATA =================

    def loadPenggajianData(self):
        data = [
            [1, "Budi Santoso", "Programmer", "Jan 2025", 6000000, 1500000],
            [2, "Siti Nurhaliza", "HRD", "Jan 2025", 5500000, 1200000],
            [3, "Ahmad Yani", "Finance", "Jan 2025", 5800000, 1300000],
            [4, "Dewi Lestari", "Marketing", "Jan 2025", 5000000, 1000000],
        ]

        self.tableWidget.setRowCount(len(data))

        for row, item in enumerate(data):
            gaji_bersih = item[4] + item[5]

            row_data = item + [gaji_bersih]

            for col, value in enumerate(row_data):
                cell = QTableWidgetItem(str(value))
                cell.setTextAlignment(Qt.AlignCenter)
                self.tableWidget.setItem(row, col, cell)

            # Tombol detail
            btn = QPushButton("Detail")
            btn.setStyleSheet("background:#007bff;color:white;")
            btn.clicked.connect(lambda _, r=row: self.detailGaji(r))
            self.tableWidget.setCellWidget(row, 7, btn)

        print("✓ Data penggajian dimuat")

    # ================= ACTION =================

    def detailGaji(self, row):
        nama = self.tableWidget.item(row, 1).text()
        periode = self.tableWidget.item(row, 3).text()
        gaji = self.tableWidget.item(row, 6).text()

        QMessageBox.information(
            self,
            "Detail Gaji",
            f"Nama: {nama}\nPeriode: {periode}\nGaji Bersih: Rp {gaji}"
        )

    def cetakLaporan(self):
        QMessageBox.information(
            self,
            "Cetak Laporan",
            "Laporan penggajian akan dicetak ke PDF"
        )

    def inputGajiBaru(self):
        QMessageBox.information(
            self,
            "Input Gaji",
            "Form input gaji baru akan dibuka"
        )

    # ================= NAVIGASI =================

    def goToDashboard(self):
        if self.dashboard_admin:
            self.dashboard_admin.show()
            self.close()

    def goToPegawai(self):
        QMessageBox.information(self, "Pegawai", "Menu Pegawai")

    def goToAbsensi(self):
        QMessageBox.information(self, "Absensi", "Menu Absensi")

    def goToPenggajian(self):
        QMessageBox.information(self, "Penggajian", "Anda sudah di Penggajian")


# ================= MAIN =================

def main():
    app = QApplication(sys.argv)

    dummy_user = {
        "id": 1,
        "username": "admin",
        "nama": "Admin HR",
        "level": "Super Admin"
    }

    window = LaporanPenggajianWindow(dummy_user)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
