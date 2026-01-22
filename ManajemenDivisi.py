import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import (
    QMainWindow, QApplication, QMessageBox
)


class ManajemenDivisiWindow(QMainWindow):
    def __init__(self, user_data=None, dashboard_admin=None):
        super().__init__()

        # === LOAD UI ===
        ui_path = self.load_ui("Manajaemen Divisi.ui")
        uic.loadUi(ui_path, self)

        self.user_data = user_data or {
            "nama": "Admin HR",
            "level": "Super Admin"
        }
        self.dashboard_admin = dashboard_admin

        self.initUserInfo()
        self.connectSidebar()
        self.connectDivisiButtons()

    # ================= UTIL =================
    def load_ui(self, filename):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        ui_file = os.path.join(current_dir, filename)

        if not os.path.exists(ui_file):
            raise FileNotFoundError(f"UI '{filename}' tidak ditemukan")

        return ui_file

    # ================= USER INFO =================
    def initUserInfo(self):
        if hasattr(self, "label_3"):
            self.label_3.setText(self.user_data["nama"])
        if hasattr(self, "label_4"):
            self.label_4.setText(self.user_data["level"])

    # ================= SIDEBAR =================
    def connectSidebar(self):
        self.pushButton_16.clicked.connect(self.goDashboard)
        self.pushButton_17.clicked.connect(self.goPegawai)
        self.pushButton_18.clicked.connect(self.goAbsensi)
        self.pushButton_19.clicked.connect(self.goPenggajian)

        self.pushButton_20.clicked.connect(self.goDivisi)
        self.pushButton_21.clicked.connect(self.goJabatan)
        self.pushButton_22.clicked.connect(self.goShift)
        self.pushButton_23.clicked.connect(self.goJenisCuti)

        self.pushButton_24.clicked.connect(self.goSaldoCuti)
        self.pushButton_25.clicked.connect(self.goCuti)
        self.pushButton_26.clicked.connect(self.goLembur)
        self.pushButton_27.clicked.connect(self.goJadwalShift)

        self.pushButton_28.clicked.connect(self.goLaporan)
        self.pushButton_29.clicked.connect(self.goPengumuman)
        self.pushButton_30.clicked.connect(self.goPengaturan)

    # ================= DIVISI BUTTON =================
    def connectDivisiButtons(self):
        # Finance
        self.pushButton.clicked.connect(lambda: self.editDivisi("Finance"))
        self.pushButton_2.clicked.connect(lambda: self.hapusDivisi("Finance"))

        # HR
        self.pushButton_3.clicked.connect(lambda: self.editDivisi("Human Resources"))
        self.pushButton_4.clicked.connect(lambda: self.hapusDivisi("Human Resources"))

        # IT
        self.pushButton_5.clicked.connect(lambda: self.editDivisi("IT Support"))
        self.pushButton_6.clicked.connect(lambda: self.hapusDivisi("IT Support"))

        # Marketing
        self.pushButton_7.clicked.connect(lambda: self.editDivisi("Marketing"))
        self.pushButton_8.clicked.connect(lambda: self.hapusDivisi("Marketing"))

    # ================= ACTION =================
    def editDivisi(self, nama_divisi):
        QMessageBox.information(
            self,
            "Edit Divisi",
            f"Edit data divisi: {nama_divisi}"
        )

    def hapusDivisi(self, nama_divisi):
        confirm = QMessageBox.question(
            self,
            "Hapus Divisi",
            f"Yakin ingin menghapus divisi {nama_divisi}?",
            QMessageBox.Yes | QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            QMessageBox.information(
                self,
                "Berhasil",
                f"Divisi {nama_divisi} berhasil dihapus"
            )

    # ================= NAVIGASI =================
    def goDashboard(self):
        QMessageBox.information(self, "Navigasi", "Ke Dashboard")

    def goPegawai(self):
        QMessageBox.information(self, "Navigasi", "Ke Pegawai")

    def goAbsensi(self):
        QMessageBox.information(self, "Navigasi", "Ke Absensi")

    def goPenggajian(self):
        QMessageBox.information(self, "Navigasi", "Ke Penggajian")

    def goDivisi(self):
        QMessageBox.information(self, "Info", "Anda sudah di Manajemen Divisi")

    def goJabatan(self):
        QMessageBox.information(self, "Navigasi", "Ke Jabatan")

    def goShift(self):
        QMessageBox.information(self, "Navigasi", "Ke Shift")

    def goJenisCuti(self):
        QMessageBox.information(self, "Navigasi", "Ke Jenis Cuti")

    def goSaldoCuti(self):
        QMessageBox.information(self, "Navigasi", "Ke Saldo Cuti")

    def goCuti(self):
        QMessageBox.information(self, "Navigasi", "Ke Cuti")

    def goLembur(self):
        QMessageBox.information(self, "Navigasi", "Ke Lembur")

    def goJadwalShift(self):
        QMessageBox.information(self, "Navigasi", "Ke Jadwal Shift")

    def goLaporan(self):
        QMessageBox.information(self, "Navigasi", "Ke Laporan")

    def goPengumuman(self):
        QMessageBox.information(self, "Navigasi", "Ke Pengumuman")

    def goPengaturan(self):
        QMessageBox.information(self, "Navigasi", "Ke Pengaturan")


# ================= MAIN =================
def main():
    app = QApplication(sys.argv)

    user = {
        "nama": "Admin HR",
        "level": "Super Admin"
    }

    window = ManajemenDivisiWindow(user)
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
