import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMainWindow, QApplication, QMessageBox, QTableWidgetItem
from PyQt5.QtCore import Qt

class JenisCutiWindow(QMainWindow):
    def __init__(self, user_data, dashboard_admin=None):
        super(JenisCutiWindow, self).__init__()
        
        # Load file UI dengan path dinamis
        ui_file = self.find_ui_file('JenisCuti.ui')
        if ui_file:
            uic.loadUi(ui_file, self)
        else:
            raise FileNotFoundError(
                "File JenisCuti.ui tidak ditemukan!\n"
                "Pastikan file UI ada di salah satu lokasi:\n"
                "1. Folder yang sama dengan JenisCuti.py\n"
                "2. Folder Admin\n"
                "3. Folder root project"
            )
        
        # Simpan data user dan referensi ke dashboard admin
        self.user_data = user_data
        self.dashboard_admin = dashboard_admin
        
        # Setup UI
        self.setupUI()
        
        # Connect buttons
        self.connectButtons()
        
        # Load data
        self.loadCutiData()
    
    def find_ui_file(self, filename):
        """Mencari file UI di beberapa lokasi"""
        # Dapatkan path script saat ini
        current_file = os.path.abspath(__file__)
        current_dir = os.path.dirname(current_file)
        parent_dir = os.path.dirname(current_dir)
        
        # Lokasi yang mungkin
        search_paths = [
            current_dir,                              # Folder saat ini
            os.path.join(current_dir, 'Admin'),      # Subfolder Admin
            parent_dir,                               # Root project
            os.path.join(parent_dir, 'Admin'),       # Folder Admin dari root
            os.getcwd(),                              # Current working directory
            os.path.join(os.getcwd(), 'Admin'),      # Admin dari CWD
        ]
        
        for path in search_paths:
            ui_path = os.path.join(path, filename)
            if os.path.exists(ui_path):
                print(f"✓ File UI ditemukan: {ui_path}")
                return ui_path
        
        print(f"✗ File {filename} tidak ditemukan!")
        return None
        
    def setupUI(self):
        """Setup tampilan UI"""
        # Set window title
        self.setWindowTitle(f"Jenis Cuti - {self.user_data.get('nama')}")
        
        # Update label admin info
        if hasattr(self, 'label_3'):
            self.label_3.setText(self.user_data.get('nama', 'Admin HR'))
        if hasattr(self, 'label_4'):
            self.label_4.setText(self.user_data.get('level', 'Super Admin'))
        
        # Setup table jika ada
        if hasattr(self, 'tableWidget'):
            self.setupTable()
        
    def setupTable(self):
        """Setup tabel persetujuan cuti"""
        # Set header tabel
        headers = ["No", "Pegawai", "Jenis Cuti", "Durasi", "Atasan", "Status"]
        self.tableWidget.setColumnCount(len(headers))
        self.tableWidget.setHorizontalHeaderLabels(headers)
        
        # Set column width
        self.tableWidget.setColumnWidth(0, 50)   # No
        self.tableWidget.setColumnWidth(1, 150)  # Pegawai
        self.tableWidget.setColumnWidth(2, 120)  # Jenis Cuti
        self.tableWidget.setColumnWidth(3, 100)  # Durasi
        self.tableWidget.setColumnWidth(4, 150)  # Atasan
        self.tableWidget.setColumnWidth(5, 150)  # Status
        
    def connectButtons(self):
        """Menghubungkan semua tombol"""
        # Sidebar Menu - Manajemen Utama
        if hasattr(self, 'pushButton_16'):
            self.pushButton_16.clicked.connect(self.goToDashboard)
        if hasattr(self, 'pushButton_17'):
            self.pushButton_17.clicked.connect(self.goToPegawai)
        if hasattr(self, 'pushButton_18'):
            self.pushButton_18.clicked.connect(self.goToAbsensi)
        if hasattr(self, 'pushButton_19'):
            self.pushButton_19.clicked.connect(self.goToPenggajian)
        
        # Sidebar Menu - Master Data
        if hasattr(self, 'pushButton_20'):
            self.pushButton_20.clicked.connect(self.goToDivisi)
        if hasattr(self, 'pushButton_21'):
            self.pushButton_21.clicked.connect(self.goToJabatan)
        if hasattr(self, 'pushButton_22'):
            self.pushButton_22.clicked.connect(self.goToShift)
        if hasattr(self, 'pushButton_23'):
            self.pushButton_23.clicked.connect(self.goToJenisCuti)
        
        # Sidebar Menu - Operasional
        if hasattr(self, 'pushButton_24'):
            self.pushButton_24.clicked.connect(self.goToSaldoCuti)
        if hasattr(self, 'pushButton_25'):
            self.pushButton_25.clicked.connect(self.goToCuti)
        if hasattr(self, 'pushButton_26'):
            self.pushButton_26.clicked.connect(self.goToLembur)
        if hasattr(self, 'pushButton_27'):
            self.pushButton_27.clicked.connect(self.goToJadwalShift)
        
        # Sidebar Menu - Lainnya
        if hasattr(self, 'pushButton_28'):
            self.pushButton_28.clicked.connect(self.goToLaporan)
        if hasattr(self, 'pushButton_29'):
            self.pushButton_29.clicked.connect(self.goToPengumuman)
        if hasattr(self, 'pushButton_30'):
            self.pushButton_30.clicked.connect(self.goToPengaturan)
        
        # Tombol Edit Jenis Cuti
        if hasattr(self, 'pushButton_9'):
            self.pushButton_9.clicked.connect(lambda: self.editJenisCuti("Cuti Besar"))
        if hasattr(self, 'pushButton_10'):
            self.pushButton_10.clicked.connect(lambda: self.editJenisCuti("Cuti Melahirkan"))
        if hasattr(self, 'pushButton_11'):
            self.pushButton_11.clicked.connect(lambda: self.editJenisCuti("Cuti Menikah"))
        if hasattr(self, 'pushButton_12'):
            self.pushButton_12.clicked.connect(lambda: self.editJenisCuti("Cuti Sakit"))
        
        print("✓ Semua tombol JenisCuti terhubung")
        
    def loadCutiData(self):
        """Load data persetujuan cuti ke tabel"""
        if not hasattr(self, 'tableWidget'):
            print("⚠ TableWidget tidak ditemukan di UI")
            return
            
        # Data dummy untuk testing
        data_cuti = [
            ["1", "Budi Santoso", "Cuti Tahunan", "5 Hari", "Manager HR", "Pending"],
            ["2", "Siti Nurhaliza", "Cuti Sakit", "3 Hari", "Supervisor IT", "Pending"],
            ["3", "Ahmad Yani", "Cuti Menikah", "3 Hari", "Manager Finance", "Disetujui"],
            ["4", "Dewi Lestari", "Cuti Melahirkan", "90 Hari", "Direktur", "Disetujui"],
            ["5", "Eko Prasetyo", "Cuti Tahunan", "2 Hari", "Manager IT", "Ditolak"],
        ]
        
        self.tableWidget.setRowCount(len(data_cuti))
        
        for row, data in enumerate(data_cuti):
            for col, value in enumerate(data):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignCenter)
                
                # Warna untuk status
                if col == 5:  # Kolom Status
                    if value == "Pending":
                        item.setBackground(Qt.yellow)
                    elif value == "Disetujui":
                        item.setBackground(Qt.green)
                    elif value == "Ditolak":
                        item.setBackground(Qt.red)
                
                self.tableWidget.setItem(row, col, item)
        
        print(f"✓ Data cuti dimuat: {len(data_cuti)} pengajuan")
    
    def editJenisCuti(self, jenis):
        """Edit jenis cuti"""
        QMessageBox.information(
            self,
            "Edit Jenis Cuti",
            f"Fitur edit untuk {jenis} akan ditampilkan di sini.\n\n"
            f"Anda dapat mengatur:\n"
            f"- Nama jenis cuti\n"
            f"- Durasi maksimal\n"
            f"- Persyaratan\n"
            f"- Status aktif/nonaktif"
        )
        print(f"Edit jenis cuti: {jenis}")
    
    # ===== NAVIGASI MENU =====
    
    def goToDashboard(self):
        """Kembali ke Dashboard"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Dashboard")
        if self.dashboard_admin:
            self.dashboard_admin.show()
            self.close()
        else:
            QMessageBox.information(self, "Dashboard", "Kembali ke Dashboard")
    
    def goToPegawai(self):
        """Navigasi ke menu Pegawai"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Pegawai")
        if self.dashboard_admin:
            self.dashboard_admin.openManajemenPegawai()
            self.close()
        else:
            QMessageBox.information(self, "Pegawai", "Menu Data Pegawai")
    
    def goToAbsensi(self):
        """Navigasi ke menu Absensi"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Absensi")
        if self.dashboard_admin:
            self.dashboard_admin.openLaporanAbsensi()
            self.close()
        else:
            QMessageBox.information(self, "Absensi", "Menu Absensi Pegawai")
    
    def goToPenggajian(self):
        """Navigasi ke menu Penggajian"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Penggajian")
        if self.dashboard_admin:
            self.dashboard_admin.openLaporanPenggajian()
            self.close()
        else:
            QMessageBox.information(self, "Penggajian", "Menu Penggajian")
    
    def goToDivisi(self):
        """Navigasi ke menu Divisi"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Divisi")
        if self.dashboard_admin:
            self.dashboard_admin.openManajemenDivisi()
            self.close()
        else:
            QMessageBox.information(self, "Divisi", "Menu Master Data Divisi")
    
    def goToJabatan(self):
        """Navigasi ke menu Jabatan"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Jabatan")
        if self.dashboard_admin:
            self.dashboard_admin.openManajemenJabatan()
            self.close()
        else:
            QMessageBox.information(self, "Jabatan", "Menu Master Data Jabatan")
    
    def goToShift(self):
        """Navigasi ke menu Shift"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Shift")
        if self.dashboard_admin:
            self.dashboard_admin.openManajemenShift()
            self.close()
        else:
            QMessageBox.information(self, "Shift", "Menu Master Data Shift")
    
    def goToJenisCuti(self):
        """Menu Jenis Cuti (halaman saat ini)"""
        print(f"{self.user_data.get('nama')} - Sudah di halaman Jenis Cuti")
        QMessageBox.information(
            self, 
            "Jenis Cuti", 
            "Anda sudah berada di halaman Jenis Cuti"
        )
    
    def goToSaldoCuti(self):
        """Navigasi ke menu Saldo Cuti"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Saldo Cuti")
        if self.dashboard_admin:
            self.dashboard_admin.openSaldoCuti()
            self.close()
        else:
            QMessageBox.information(self, "Saldo Cuti", "Menu Saldo Cuti Pegawai")
    
    def goToCuti(self):
        """Navigasi ke menu Cuti"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Cuti")
        if self.dashboard_admin:
            self.dashboard_admin.openPengajuanCuti()
            self.close()
        else:
            QMessageBox.information(self, "Cuti", "Menu Pengajuan Cuti")
    
    def goToLembur(self):
        """Navigasi ke menu Lembur"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Lembur")
        if self.dashboard_admin:
            self.dashboard_admin.openLembur()
            self.close()
        else:
            QMessageBox.information(self, "Lembur", "Menu Data Lembur")
    
    def goToJadwalShift(self):
        """Navigasi ke menu Jadwal Shift"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Jadwal Shift")
        if self.dashboard_admin:
            self.dashboard_admin.openJadwalShift()
            self.close()
        else:
            QMessageBox.information(self, "Jadwal Shift", "Menu Jadwal Shift Pegawai")
    
    def goToLaporan(self):
        """Navigasi ke menu Laporan"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Laporan")
        if self.dashboard_admin:
            self.dashboard_admin.openLaporan()
            self.close()
        else:
            QMessageBox.information(self, "Laporan", "Menu Laporan Sistem")
    
    def goToPengumuman(self):
        """Navigasi ke menu Pengumuman"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Pengumuman")
        if self.dashboard_admin:
            self.dashboard_admin.openPengumuman()
            self.close()
        else:
            QMessageBox.information(self, "Pengumuman", "Menu Pengumuman")
    
    def goToPengaturan(self):
        """Navigasi ke menu Pengaturan"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Pengaturan")
        if self.dashboard_admin:
            self.dashboard_admin.openPengaturan()
            self.close()
        else:
            QMessageBox.information(self, "Pengaturan", "Menu Pengaturan Sistem")
    
    def closeEvent(self, event):
        """Override close event"""
        if self.dashboard_admin:
            self.dashboard_admin.show()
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
    
    window = JenisCutiWindow(dummy_user)
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()