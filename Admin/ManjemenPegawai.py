import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox


class ManajemenPegawai(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        # ===============================
        # LOAD UI (AMAN ADA SPASI)
        # ===============================
        ui_path = os.path.join(os.path.dirname(__file__), "Manejemen Pegawai.ui")
        uic.loadUi(ui_path, self)

        # ===============================
        # SIDEBAR NAVIGATION
        # ===============================
        self.pushButton.clicked.connect(lambda: self.info("Dashboard"))
        self.pushButton_2.clicked.connect(lambda: self.info("Pegawai"))
        self.pushButton_3.clicked.connect(lambda: self.info("Absensi"))
        self.pushButton_4.clicked.connect(lambda: self.info("Penggajian"))

        self.pushButton_5.clicked.connect(lambda: self.info("Divisi"))
        self.pushButton_6.clicked.connect(lambda: self.info("Jabatan"))
        self.pushButton_7.clicked.connect(lambda: self.info("Shift"))
        self.pushButton_8.clicked.connect(lambda: self.info("Jenis Cuti"))

        self.pushButton_9.clicked.connect(lambda: self.info("Saldo Cuti"))
        self.pushButton_10.clicked.connect(lambda: self.info("Cuti"))
        self.pushButton_11.clicked.connect(lambda: self.info("Lembur"))
        self.pushButton_12.clicked.connect(lambda: self.info("Jadwal Shift"))

        self.pushButton_13.clicked.connect(lambda: self.info("Laporan"))
        self.pushButton_14.clicked.connect(lambda: self.info("Pengumuman"))
        self.pushButton_15.clicked.connect(lambda: self.info("Pengaturan"))

        # ===============================
        # ACTION BUTTON
        # ===============================
        self.pushButton_16.clicked.connect(self.export_data)
        self.pushButton_17.clicked.connect(self.tambah_pegawai)

        # ===============================
        # CARD PEGAWAI 1
        # ===============================
        self.pushButton_18.clicked.connect(lambda: self.detail_pegawai("Rahmat Ramadhan"))
        self.pushButton_19.clicked.connect(lambda: self.edit_pegawai("Rahmat Ramadhan"))

        # ===============================
        # CARD PEGAWAI 2
        # ===============================
        self.pushButton_20.clicked.connect(lambda: self.detail_pegawai("Adita Misdayanti"))
        self.pushButton_21.clicked.connect(lambda: self.edit_pegawai("Adita Misdayanti"))

    # ==================================================
    # FUNGSI UMUM
    # ==================================================
    def info(self, menu):
        QMessageBox.information(self, "Menu", f"Membuka menu {menu}")

    def export_data(self):
        QMessageBox.information(self, "Export", "Data pegawai berhasil diexport")

    def tambah_pegawai(self):
        QMessageBox.information(self, "Tambah Pegawai", "Form tambah pegawai dibuka")

    def detail_pegawai(self, nama):
        QMessageBox.information(self, "Detail Pegawai", f"Menampilkan detail {nama}")

    def edit_pegawai(self, nama):
        QMessageBox.information(self, "Edit Pegawai", f"Mengedit data {nama}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = ManajemenPegawai()
    window.show()
    sys.exit(app.exec_())
