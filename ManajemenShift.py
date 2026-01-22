import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox


class ManajemenShift(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        # ===== LOAD UI (AMAN ADA SPASI) =====
        ui_path = os.path.join(os.path.dirname(__file__), "Manajemen Shift.ui")
        uic.loadUi(ui_path, self)

        # ===== KONEKSI TOMBOL SESUAI UI XML =====
        self.pushButton.clicked.connect(lambda: self.edit_shift("Pagi"))
        self.pushButton_2.clicked.connect(lambda: self.hapus_shift("Pagi"))

        self.pushButton_3.clicked.connect(lambda: self.edit_shift("Lebaran"))
        self.pushButton_4.clicked.connect(lambda: self.hapus_shift("Lebaran"))

        self.pushButton_5.clicked.connect(lambda: self.edit_shift("Weekend"))
        self.pushButton_6.clicked.connect(lambda: self.hapus_shift("Weekend"))

        self.pushButton_7.clicked.connect(lambda: self.edit_shift("Siang"))
        self.pushButton_8.clicked.connect(lambda: self.hapus_shift("Siang"))

        self.pushButton_9.clicked.connect(lambda: self.edit_shift("Malam"))
        self.pushButton_10.clicked.connect(lambda: self.hapus_shift("Malam"))

    # ===== FUNGSI EDIT =====
    def edit_shift(self, nama_shift):
        QMessageBox.information(
            self,
            "Edit Shift",
            f"Edit data shift: {nama_shift}"
        )

    # ===== FUNGSI HAPUS =====
    def hapus_shift(self, nama_shift):
        konfirmasi = QMessageBox.question(
            self,
            "Hapus Shift",
            f"Yakin ingin menghapus shift {nama_shift}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            QMessageBox.information(
                self,
                "Dihapus",
                f"Shift {nama_shift} berhasil dihapus"
            )


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = ManajemenShift()
    window.show()
    sys.exit(app.exec_())
