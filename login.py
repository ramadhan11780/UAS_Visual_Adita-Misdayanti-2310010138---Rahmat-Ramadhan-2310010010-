import sys
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QWidget, QApplication, QMessageBox
from database import login_user, Database

class LoginForm(QWidget):
    def __init__(self):
        super(LoginForm, self).__init__()
        
        # Load file UI
        uic.loadUi('Login.ui', self)
        
        # Data user yang berhasil login
        self.logged_user = None
        
        # Window references
        self.admin_window = None
        self.pegawai_window = None
        
        # Test koneksi database saat aplikasi dibuka
        self.test_database_connection()
        
        # Menghubungkan tombol dengan fungsi
        self.connectButtons()
        
    def test_database_connection(self):
        """Test koneksi ke database"""
        db = Database()
        if not db.connect():
            QMessageBox.critical(
                self,
                "Error Database",
                "Tidak dapat terhubung ke database!\n\n"
                "Pastikan:\n"
                "1. MySQL sudah berjalan\n"
                "2. Database 'abseni_pegawai' sudah dibuat\n"
                "3. Konfigurasi di database.py sudah benar"
            )
        else:
            print("✓ Koneksi database berhasil!")
            db.disconnect()
        
    def connectButtons(self):
        """Menghubungkan tombol OK dan Cancel"""
        # Tombol OK untuk login
        self.buttonBox.accepted.connect(self.login)
        
        # Tombol Cancel untuk keluar
        self.buttonBox.rejected.connect(self.cancel)
        
    def login(self):
        """Fungsi untuk proses login dengan database"""
        username = self.lineUser_2.text().strip()
        password = self.linePass_2.text()
        level = self.comboLevel_2.currentText()
        
        # Validasi input kosong
        if not username or not password:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Username dan Password tidak boleh kosong!"
            )
            return
        
        # Cek kredensial di database
        user_data = login_user(username, password, level)
        
        if user_data:
            # Login berhasil
            self.logged_user = user_data
            
            QMessageBox.information(
                self,
                "Login Berhasil",
                f"Selamat datang, {user_data.get('nama', username)}!\n"
                f"Anda login sebagai {level}"
            )
            
            print(f"Login berhasil - User: {username}, Level: {level}")
            print(f"Data user: {user_data}")
            
            # Buka window sesuai level
            if level == "Admin":
                self.openAdminWindow(user_data)
            else:
                self.openPegawaiWindow(user_data)
            
            # Sembunyikan form login (jangan close, biar bisa kembali)
            self.hide()
        else:
            # Login gagal
            QMessageBox.warning(
                self,
                "Login Gagal",
                "Username, Password, atau Level tidak sesuai!\n\n"
                "Silakan periksa kembali data login Anda."
            )
            print(f"Login gagal - Username: {username}, Level: {level}")
    
    def openAdminWindow(self, user_data):
        """Membuka window Admin"""
        try:
            from admin import DashboardAdmin
            self.admin_window = DashboardAdmin(user_data, self)
            self.admin_window.show()
            print(f"Dashboard Admin dibuka untuk: {user_data.get('nama')}")
        except ImportError as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Tidak dapat membuka Dashboard Admin!\n\n"
                f"Error: {str(e)}\n\n"
                f"Pastikan file admin.py sudah ada."
            )
            self.show()
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Terjadi kesalahan:\n{str(e)}"
            )
            self.show()
    
    def openPegawaiWindow(self, user_data):
        """Membuka window Pegawai"""
        try:
            # Import dari folder Dasboard Pegawai
            import sys
            import os
            
            # Tambahkan path folder Dashboard Pegawai
            pegawai_path = os.path.join(os.path.dirname(__file__), 'Dasboard Pegawai')
            if pegawai_path not in sys.path:
                sys.path.insert(0, pegawai_path)
            
            # Import DashboardPegawai (sesuaikan dengan nama class di file pegawai)
            from pegawai import DashboardPegawai
            
            self.pegawai_window = DashboardPegawai(user_data, self)
            self.pegawai_window.show()
            print(f"Dashboard Pegawai dibuka untuk: {user_data.get('nama')}")
        except ImportError as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Tidak dapat membuka Dashboard Pegawai!\n\n"
                f"Error: {str(e)}\n\n"
                f"Pastikan file pegawai.py sudah ada di folder 'Dasboard Pegawai'."
            )
            self.show()
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Terjadi kesalahan:\n{str(e)}"
            )
            self.show()
    
    def showLoginForm(self):
        """Menampilkan kembali form login (dipanggil dari dashboard saat logout)"""
        self.show()
        # Reset form
        self.lineUser_2.clear()
        self.linePass_2.clear()
        self.comboLevel_2.setCurrentIndex(0)
        self.logged_user = None
    
    def cancel(self):
        """Fungsi untuk membatalkan login dan keluar"""
        reply = QMessageBox.question(
            self,
            'Konfirmasi',
            'Apakah Anda yakin ingin keluar?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            print("User membatalkan login")
            QApplication.quit()

def main():
    app = QApplication(sys.argv)
    login = LoginForm()
    login.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()