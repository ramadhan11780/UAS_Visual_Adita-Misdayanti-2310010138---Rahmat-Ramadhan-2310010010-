import sys
import os
import pymysql
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox, QInputDialog


class ManajemenShift(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        # =========================
        # LOAD UI (AMAN WALAU ADA SPASI)
        # =========================
        ui_path = os.path.join(os.path.dirname(__file__), "Manajemen Shift.ui")
        uic.loadUi(ui_path, self)

        # =========================
        # KONEKSI DATABASE
        # =========================
        self.db = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="Abseni_Pegawai"
        )

        # =========================
        # KONEKSI TOMBOL (SESUIKAN DENGAN UI)
        # =========================
        self.pushButton.clicked.connect(lambda: self.edit_shift(1))
        self.pushButton_2.clicked.connect(lambda: self.hapus_shift(1))

        self.pushButton_3.clicked.connect(lambda: self.edit_shift(2))
        self.pushButton_4.clicked.connect(lambda: self.hapus_shift(2))

        self.pushButton_5.clicked.connect(lambda: self.edit_shift(3))
        self.pushButton_6.clicked.connect(lambda: self.hapus_shift(3))

    # =========================
    # EDIT SHIFT
    # =========================
    def edit_shift(self, id_shift):
        cursor = self.db.cursor()
        cursor.execute(
            "SELECT nama_shift, jam_masuk, jam_keluar FROM shift WHERE id=%s",
            (id_shift,)
        )
        data = cursor.fetchone()

        if not data:
            QMessageBox.warning(self, "Error", "Data shift tidak ditemukan")
            return

        nama_shift, jam_masuk, jam_keluar = data

        nama_baru, ok = QInputDialog.getText(
            self, "Edit Shift", "Nama Shift:", text=nama_shift
        )
        if not ok:
            return

        masuk_baru, ok = QInputDialog.getText(
            self, "Edit Jam Masuk", "Jam Masuk:", text=jam_masuk
        )
        if not ok:
            return

        keluar_baru, ok = QInputDialog.getText(
            self, "Edit Jam Keluar", "Jam Keluar:", text=jam_keluar
        )
        if not ok:
            return

        cursor.execute("""
            UPDATE shift
            SET nama_shift=%s, jam_masuk=%s, jam_keluar=%s
            WHERE id=%s
        """, (nama_baru, masuk_baru, keluar_baru, id_shift))

        self.db.commit()
        QMessageBox.information(self, "Sukses", "Data shift berhasil diubah")

    # =========================
    # HAPUS SHIFT
    # =========================
    def hapus_shift(self, id_shift):
        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin ingin menghapus shift ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            cursor = self.db.cursor()
            cursor.execute("DELETE FROM shift WHERE id=%s", (id_shift,))
            self.db.commit()
            QMessageBox.information(self, "Sukses", "Shift berhasil dihapus")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = ManajemenShift()
    window.show()
    sys.exit(app.exec_())
