import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMainWindow, QApplication, QMessageBox

class DashboardAdmin(QMainWindow):
    def __init__(self, user_data, login_form):
        super(DashboardAdmin, self).__init__()
        
        # Load file UI (sesuaikan dengan nama file yang sebenarnya)
        ui_file = self.find_ui_file('DasboardAdmin.ui')  # Typo di file: DasboardAdmin bukan DashboardAdmin
        if ui_file:
            uic.loadUi(ui_file, self)
        else:
            raise FileNotFoundError("File DasboardAdmin.ui tidak ditemukan!")
        
        # Simpan data user dan referensi ke login form
        self.user_data = user_data
        self.login_form = login_form
        
        # Window references untuk sub-menu
        self.sub_windows = {}
        
        # Setup UI
        self.setupUI()
        
        # Connect buttons
        self.connectButtons()
        
    def find_ui_file(self, filename):
        """Mencari file UI di beberapa lokasi"""
        # Dapatkan path script saat ini
        current_file = os.path.abspath(__file__)
        current_dir = os.path.dirname(current_file)
        parent_dir = os.path.dirname(current_dir)
        
        # Lokasi yang mungkin (diperluas)
        search_paths = [
            current_dir,                              # Folder Admin
            os.path.join(current_dir, 'Admin'),      # Subfolder Admin di Admin
            parent_dir,                               # Root project
            os.path.join(parent_dir, 'Admin'),       # Folder Admin dari root
            os.getcwd(),                              # Current working directory
            os.path.join(os.getcwd(), 'Admin'),      # Admin dari CWD
        ]
        
        print(f"\n🔍 Mencari file: {filename}")
        print(f"📂 Script location: {current_file}")
        
        for path in search_paths:
            ui_path = os.path.join(path, filename)
            print(f"   Checking: {ui_path}")
            if os.path.exists(ui_path):
                print(f"✓ File UI ditemukan: {ui_path}\n")
                return ui_path
        
        # Jika tidak ditemukan, tampilkan daftar file .ui yang ada
        print(f"\n✗ File {filename} tidak ditemukan!")
        print("\n📋 File .ui yang tersedia di folder Admin:")
        admin_folder = os.path.join(parent_dir, 'Admin')
        if os.path.exists(admin_folder):
            for file in os.listdir(admin_folder):
                if file.endswith('.ui'):
                    print(f"   - {file}")
        
        return None
    
    def setupUI(self):
        """Setup tampilan UI"""
        self.setWindowTitle(f"Dashboard Admin - {self.user_data.get('nama')}")
        
        # Update label admin info jika ada
        if hasattr(self, 'label_3'):
            self.label_3.setText(self.user_data.get('nama', 'Admin HR'))
        if hasattr(self, 'label_4'):
            self.label_4.setText(self.user_data.get('level', 'Super Admin'))
    
    def connectButtons(self):
        """Menghubungkan semua tombol sidebar"""
        # Cek tombol mana yang ada di UI
        button_mapping = {
            'pushButton_16': ('Dashboard', self.showDashboard),
            'pushButton_17': ('Pegawai', self.openManajemenPegawai),
            'pushButton_18': ('Absensi', self.openLaporanAbsensi),
            'pushButton_19': ('Penggajian', self.openLaporanPenggajian),
            'pushButton_20': ('Divisi', self.openManajemenDivisi),
            'pushButton_21': ('Jabatan', self.openManajemenJabatan),
            'pushButton_22': ('Shift', self.openManajemenShift),
            'pushButton_23': ('Jenis Cuti', self.openJenisCuti),
            'pushButton_24': ('Saldo Cuti', self.openSaldoCuti),
            'pushButton_25': ('Cuti', self.openPengajuanCuti),
            'pushButton_26': ('Lembur', self.openLembur),
            'pushButton_27': ('Jadwal Shift', self.openJadwalShift),
            'pushButton_28': ('Laporan', self.openLaporan),
            'pushButton_29': ('Pengumuman', self.openPengumuman),
            'pushButton_30': ('Pengaturan', self.openPengaturan),
        }
        
        for button_name, (label, function) in button_mapping.items():
            if hasattr(self, button_name):
                button = getattr(self, button_name)
                button.clicked.connect(function)
                print(f"✓ Button {button_name} ({label}) terhubung")
    
    def showDashboard(self):
        """Menampilkan dashboard (halaman saat ini)"""
        QMessageBox.information(self, "Dashboard", "Anda sudah berada di Dashboard")
    
    def openManajemenPegawai(self):
        """Buka menu Manajemen Pegawai"""
        self.openSubWindow('ManajemenPegawai', 'Manejemen Pegawai.ui')  # Typo di file
    
    def openLaporanAbsensi(self):
        """Buka menu Laporan Absensi"""
        self.openSubWindow('LaporanAbsensi', 'Laporan Absensi.ui')
    
    def openLaporanPenggajian(self):
        """Buka menu Laporan Penggajian"""
        self.openSubWindow('LaporanPenggajian', 'Laporan Penggajian.ui')
    
    def openManajemenDivisi(self):
        """Buka menu Manajemen Divisi"""
        self.openSubWindow('ManajemenDivisi', 'Manajaemen Divisi.ui')  # Typo di file
    
    def openManajemenJabatan(self):
        """Buka menu Manajemen Jabatan"""
        self.openSubWindow('ManajemenJabatan', 'Manajemen Jabatan.ui')
    
    def openManajemenShift(self):
        """Buka menu Manajemen Shift"""
        self.openSubWindow('ManajemenShift', 'Manajemen Shift.ui')
    
    def openJenisCuti(self):
        """Buka menu Jenis Cuti"""
        try:
            # Import class JenisCutiWindow
            from JenisCuti import JenisCutiWindow
            
            # Cek apakah window sudah dibuat
            if 'JenisCuti' in self.sub_windows and self.sub_windows['JenisCuti']:
                # Jika sudah ada, tampilkan kembali
                self.sub_windows['JenisCuti'].show()
                self.sub_windows['JenisCuti'].raise_()
                self.sub_windows['JenisCuti'].activateWindow()
            else:
                # Buat window baru dengan class khusus
                window = JenisCutiWindow(self.user_data, self)
                
                # Simpan referensi
                self.sub_windows['JenisCuti'] = window
                
                # Sembunyikan dashboard saat buka sub window
                self.hide()
                
                # Tampilkan window
                window.show()
            
            print("✓ Window Jenis Cuti dibuka")
            
        except ImportError:
            # Jika class tidak ada, gunakan metode lama
            print("⚠ Class JenisCutiWindow tidak ditemukan, gunakan UI biasa")
            self.openSubWindow('JenisCuti', 'JenisCuti.ui')
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Gagal membuka Jenis Cuti!\n\nError: {str(e)}"
            )
            print(f"✗ Error membuka Jenis Cuti: {e}")
    
    def openSaldoCuti(self):
        """Buka menu Saldo Cuti"""
        self.openSubWindow('SaldoCuti', 'Saldo Cuti.ui')
    
    def openPengajuanCuti(self):
        """Buka menu Pengajuan Cuti"""
        self.openSubWindow('PengajuanCuti', 'Pengajuan Cuti.ui')
    
    def openLembur(self):
        """Buka menu Lembur"""
        self.openSubWindow('Lembur', 'Lembur.ui')
    
    def openJadwalShift(self):
        """Buka menu Jadwal Shift"""
        self.openSubWindow('JadwalShift', 'Jadwal Shift.ui')
    
    def openLaporan(self):
        """Buka menu Laporan"""
        self.openSubWindow('Laporan', 'Laporan.ui')
    
    def openPengumuman(self):
        """Buka menu Pengumuman"""
        self.openSubWindow('Pengumuman', 'Pengumuman.ui')
    
    def openPengaturan(self):
        """Buka menu Pengaturan"""
        self.openSubWindow('Pengaturan', 'Pengaturan.ui')
    
    def openSubWindow(self, window_name, ui_filename):
        """Membuka sub window secara dinamis"""
        try:
            # Cari file UI
            ui_file = self.find_ui_file(ui_filename)
            
            if not ui_file:
                QMessageBox.warning(
                    self,
                    "File Tidak Ditemukan",
                    f"File {ui_filename} tidak ditemukan!\n\n"
                    f"Pastikan file ada di folder Admin atau root project."
                )
                return
            
            # Cek apakah window sudah dibuat
            if window_name in self.sub_windows and self.sub_windows[window_name]:
                # Jika sudah ada, tampilkan kembali
                self.sub_windows[window_name].show()
                self.sub_windows[window_name].raise_()
                self.sub_windows[window_name].activateWindow()
            else:
                # Buat window baru
                window = QMainWindow()
                uic.loadUi(ui_file, window)
                
                # Set window title
                window.setWindowTitle(f"{window_name} - {self.user_data.get('nama')}")
                
                # Update info admin di sub window jika ada
                if hasattr(window, 'label_3'):
                    window.label_3.setText(self.user_data.get('nama', 'Admin HR'))
                if hasattr(window, 'label_4'):
                    window.label_4.setText(self.user_data.get('level', 'Super Admin'))
                
                # Connect sidebar buttons di sub window
                self.connectSubWindowButtons(window)
                
                # Simpan referensi
                self.sub_windows[window_name] = window
                
                # Tampilkan window
                window.show()
            
            print(f"✓ Window {window_name} dibuka")
            
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Gagal membuka {window_name}!\n\n"
                f"Error: {str(e)}"
            )
            print(f"✗ Error membuka {window_name}: {e}")
    
    def connectSubWindowButtons(self, window):
        """Connect buttons di sub window"""
        button_mapping = {
            'pushButton_16': self.showDashboard,
            'pushButton_17': self.openManajemenPegawai,
            'pushButton_18': self.openLaporanAbsensi,
            'pushButton_19': self.openLaporanPenggajian,
            'pushButton_20': self.openManajemenDivisi,
            'pushButton_21': self.openManajemenJabatan,
            'pushButton_22': self.openManajemenShift,
            'pushButton_23': self.openJenisCuti,
            'pushButton_24': self.openSaldoCuti,
            'pushButton_25': self.openPengajuanCuti,
            'pushButton_26': self.openLembur,
            'pushButton_27': self.openJadwalShift,
            'pushButton_28': self.openLaporan,
            'pushButton_29': self.openPengumuman,
            'pushButton_30': self.openPengaturan,
        }
        
        for button_name, function in button_mapping.items():
            if hasattr(window, button_name):
                button = getattr(window, button_name)
                button.clicked.connect(function)
    
    def logout(self):
        """Logout dari sistem"""
        reply = QMessageBox.question(
            self,
            'Konfirmasi Logout',
            f'Apakah Anda yakin ingin logout, {self.user_data.get("nama")}?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            print(f"{self.user_data.get('nama')} logout dari sistem")
            
            # Tutup semua sub windows
            for window in self.sub_windows.values():
                if window:
                    window.close()
            
            # Tutup dashboard dan kembali ke login
            self.close()
            self.login_form.showLoginForm()
    
    def closeEvent(self, event):
        """Override close event"""
        # Tutup semua sub windows
        for window in self.sub_windows.values():
            if window:
                window.close()
        event.accept()


def main():
    """Untuk testing standalone"""
    app = QApplication(sys.argv)
    
    # Data dummy untuk testing
    dummy_user = {
        'id': 1,
        'username': 'admin',
        'nama': 'Admin HR',
        'level': 'Admin'
    }
    
    window = DashboardAdmin(dummy_user, None)
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()