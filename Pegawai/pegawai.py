import sys
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMainWindow, QApplication, QMessageBox
from PyQt5.QtCore import QTime, QTimer
from datetime import datetime

class DashboardPegawai(QMainWindow):
    def __init__(self, user_data, login_form):
        super(DashboardPegawai, self).__init__()
        
        # Load file UI
        uic.loadUi('DashboardPegawai.ui', self)
        
        # Simpan data user dan referensi ke login form
        self.user_data = user_data
        self.login_form = login_form
        
        # Status absensi
        self.sudah_absen_masuk = False
        self.sudah_absen_keluar = False
        
        # Tampilkan informasi user
        self.displayUserInfo()
        
        # Update status waktu
        self.updateStatusAbsensi()
        
        # Menghubungkan tombol-tombol dengan fungsi
        self.connectButtons()
        
    def displayUserInfo(self):
        """Menampilkan informasi user yang login"""
        try:
            # Ambil data dari user_data
            nama = self.user_data.get('nama', 'Pegawai')
            username = self.user_data.get('username', '')
            id_pegawai = self.user_data.get('id', '')
            
            # Tampilkan nama di label atau textbox yang sesuai
            # Sesuaikan dengan nama widget di UI Anda
            # Contoh jika ada label untuk nama:
            if hasattr(self, 'labelNamaPegawai'):
                self.labelNamaPegawai.setText(nama)
            
            if hasattr(self, 'labelUsername'):
                self.labelUsername.setText(f"@{username}")
                
            if hasattr(self, 'labelIDPegawai'):
                self.labelIDPegawai.setText(f"ID: {id_pegawai}")
            
            # Update window title
            self.setWindowTitle(f"Portal Pegawai - {nama}")
            
            print(f"Dashboard Pegawai dimuat untuk: {nama} (ID: {id_pegawai})")
            
        except Exception as e:
            print(f"Error menampilkan info user: {e}")
        
    def connectButtons(self):
        """Menghubungkan tombol-tombol dengan fungsi"""
        # Tombol Sidebar Menu
        self.pushButton.clicked.connect(lambda: self.showMenu("Dashboard"))
        self.pushButton_2.clicked.connect(lambda: self.showMenu("Riwayat Absensi"))
        self.pushButton_3.clicked.connect(lambda: self.showMenu("Pengajuan Cuti"))
        self.pushButton_4.clicked.connect(lambda: self.showMenu("Jadwal Kerja"))
        self.pushButton_5.clicked.connect(lambda: self.showMenu("Pengumuman"))
        self.pushButton_6.clicked.connect(lambda: self.showMenu("Profile Saya"))
        self.pushButton_7.clicked.connect(self.kembali)
        
        # Tombol Header
        self.pushButton_8.clicked.connect(self.logout)
        
        # Tombol Absensi
        self.pushButton_9.clicked.connect(self.absenMasuk)
        self.pushButton_10.clicked.connect(self.absenKeluar)
        
        # Tombol Statistik (disabled karena hanya tampilan)
        self.pushButton_11.clicked.connect(lambda: self.showInfo("Hari Tepat Waktu", "Menampilkan riwayat kehadiran tepat waktu"))
        self.pushButton_12.clicked.connect(lambda: self.showInfo("Terlambat", "Menampilkan riwayat keterlambatan"))
        self.pushButton_13.clicked.connect(lambda: self.showInfo("Sisa Cuti", "Menampilkan saldo cuti yang tersedia"))
        self.pushButton_14.clicked.connect(lambda: self.showInfo("Lembur", "Menampilkan riwayat lembur"))
        
    def updateStatusAbsensi(self):
        """Update status absensi"""
        if not self.sudah_absen_masuk:
            self.lineEdit.setText("Status: Belum Absen")
        elif not self.sudah_absen_keluar:
            self.lineEdit.setText("Status: Sudah Absen Masuk")
        else:
            self.lineEdit.setText("Status: Absen Lengkap")
            
    def absenMasuk(self):
        """Fungsi untuk absen masuk"""
        if self.sudah_absen_masuk:
            QMessageBox.warning(self, "Peringatan", "Anda sudah melakukan absen masuk hari ini!")
            return
            
        waktu_sekarang = QTime.currentTime().toString("HH:mm:ss")
        tanggal_sekarang = datetime.now().strftime("%Y-%m-%d")
        
        reply = QMessageBox.question(
            self,
            'Konfirmasi Absen Masuk',
            f'Absen masuk pada pukul {waktu_sekarang}?\n\nApakah Anda yakin?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.Yes
        )
        
        if reply == QMessageBox.Yes:
            self.sudah_absen_masuk = True
            self.updateStatusAbsensi()
            
            # TODO: Simpan ke database
            # Simpan absensi ke database dengan user_data['id']
            print(f"Absen Masuk - ID Pegawai: {self.user_data.get('id')}")
            print(f"Tanggal: {tanggal_sekarang}, Waktu: {waktu_sekarang}")
            
            QMessageBox.information(
                self, 
                "Berhasil", 
                f"Selamat datang, {self.user_data.get('nama')}!\n\n"
                f"Absen masuk berhasil!\n"
                f"Tanggal: {tanggal_sekarang}\n"
                f"Waktu: {waktu_sekarang}"
            )
            
    def absenKeluar(self):
        """Fungsi untuk absen keluar"""
        if not self.sudah_absen_masuk:
            QMessageBox.warning(self, "Peringatan", "Anda belum melakukan absen masuk!")
            return
            
        if self.sudah_absen_keluar:
            QMessageBox.warning(self, "Peringatan", "Anda sudah melakukan absen keluar hari ini!")
            return
            
        waktu_sekarang = QTime.currentTime().toString("HH:mm:ss")
        tanggal_sekarang = datetime.now().strftime("%Y-%m-%d")
        
        reply = QMessageBox.question(
            self,
            'Konfirmasi Absen Keluar',
            f'Absen keluar pada pukul {waktu_sekarang}?\n\nApakah Anda yakin?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.Yes
        )
        
        if reply == QMessageBox.Yes:
            self.sudah_absen_keluar = True
            self.updateStatusAbsensi()
            
            # TODO: Simpan ke database
            # Update absensi di database dengan waktu keluar
            print(f"Absen Keluar - ID Pegawai: {self.user_data.get('id')}")
            print(f"Tanggal: {tanggal_sekarang}, Waktu: {waktu_sekarang}")
            
            QMessageBox.information(
                self, 
                "Berhasil", 
                f"Absen keluar berhasil!\n"
                f"Waktu: {waktu_sekarang}\n\n"
                f"Terima kasih atas kerja keras Anda hari ini, {self.user_data.get('nama')}!"
            )
            
    def showMenu(self, menu_name):
        """Menampilkan menu yang dipilih"""
        print(f"Menu {menu_name} diklik oleh {self.user_data.get('nama')}")
        QMessageBox.information(
            self,
            menu_name,
            f"Halaman {menu_name} akan ditampilkan"
        )
        
    def showInfo(self, title, message):
        """Menampilkan informasi statistik"""
        print(f"{title} diklik")
        QMessageBox.information(self, title, message)
        
    def kembali(self):
        """Fungsi untuk kembali ke halaman login"""
        reply = QMessageBox.question(
            self,
            'Konfirmasi',
            'Kembali ke halaman login?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            print(f"{self.user_data.get('nama')} kembali ke halaman login")
            self.close()
            self.login_form.showLoginForm()
            
    def logout(self):
        """Fungsi untuk logout dari aplikasi"""
        reply = QMessageBox.question(
            self,
            'Konfirmasi Keluar',
            f'Apakah Anda yakin ingin keluar, {self.user_data.get("nama")}?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            print(f"{self.user_data.get('nama')} logout dari sistem")
            self.close()
            self.login_form.showLoginForm()
    
    def closeEvent(self, event):
        """Override close event untuk memastikan tidak langsung keluar aplikasi"""
        # Jangan langsung keluar, tapi kembali ke login
        event.accept()

def main():
    """Untuk testing standalone"""
    app = QApplication(sys.argv)
    
    # Data dummy untuk testing
    dummy_user = {
        'id': 1,
        'username': 'pegawai1',
        'nama': 'John Doe',
        'level': 'Pegawai'
    }
    
    window = DashboardPegawai(dummy_user, None)
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()