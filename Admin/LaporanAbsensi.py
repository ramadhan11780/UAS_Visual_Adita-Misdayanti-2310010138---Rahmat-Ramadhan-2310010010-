import sys
import os
from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import (QMainWindow, QApplication, QMessageBox, 
                             QTableWidgetItem, QPushButton)
from PyQt5.QtCore import Qt, QDate
from datetime import datetime, timedelta

class LaporanAbsensiWindow(QMainWindow):
    def __init__(self, user_data, dashboard_admin=None):
        super(LaporanAbsensiWindow, self).__init__()
        
        # Load file UI
        ui_file = self.find_ui_file('Laporan Absensi.ui')
        if ui_file:
            uic.loadUi(ui_file, self)
        else:
            raise FileNotFoundError(
                "File 'Laporan Absensi.ui' tidak ditemukan!\n"
                "Pastikan file UI ada di folder Admin atau root project"
            )
        
        # Simpan data user dan referensi ke dashboard
        self.user_data = user_data
        self.dashboard_admin = dashboard_admin
        
        # Setup UI
        self.setupUI()
        
        # Connect buttons
        self.connectButtons()
        
        # Load data awal
        self.loadAbsensiData()
    
    def find_ui_file(self, filename):
        """Mencari file UI di beberapa lokasi"""
        current_file = os.path.abspath(__file__)
        current_dir = os.path.dirname(current_file)
        parent_dir = os.path.dirname(current_dir)
        
        search_paths = [
            current_dir,
            os.path.join(current_dir, 'Admin'),
            parent_dir,
            os.path.join(parent_dir, 'Admin'),
            os.getcwd(),
            os.path.join(os.getcwd(), 'Admin'),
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
        self.setWindowTitle(f"Laporan Absensi - {self.user_data.get('nama')}")
        
        # Update label admin info
        if hasattr(self, 'label_3'):
            self.label_3.setText(self.user_data.get('nama', 'Admin HR'))
        if hasattr(self, 'label_4'):
            self.label_4.setText(self.user_data.get('level', 'Super Admin'))
        
        # Setup date range
        if hasattr(self, 'dateEdit'):
            # Set tanggal awal bulan
            today = QDate.currentDate()
            first_day = QDate(today.year(), today.month(), 1)
            self.dateEdit.setDate(first_day)
        
        if hasattr(self, 'dateEdit_2'):
            # Set tanggal hari ini
            self.dateEdit_2.setDate(QDate.currentDate())
        
        # Setup combo boxes
        self.setupComboBoxes()
        
        # Setup table
        if hasattr(self, 'tableWidget'):
            self.setupTable()
        
        # Update statistik
        self.updateStatistik()
        
    def setupComboBoxes(self):
        """Setup combo box filter"""
        # Combo box status
        if hasattr(self, 'comboBox'):
            self.comboBox.clear()
            self.comboBox.addItems([
                "Semua Status",
                "Hadir Tepat Waktu",
                "Terlambat",
                "Izin",
                "Sakit",
                "Alpha"
            ])
        
        # Combo box divisi
        if hasattr(self, 'comboBox_2'):
            self.comboBox_2.clear()
            self.comboBox_2.addItems([
                "Semua Divisi",
                "IT & Development",
                "Human Resources",
                "Finance",
                "Marketing",
                "Operations"
            ])
    
    def setupTable(self):
        """Setup tabel absensi"""
        headers = ["Tanggal", "NIK", "Pegawai", "Divisi", "Jam Masuk", "Jam Keluar", "Status", "Aksi"]
        self.tableWidget.setColumnCount(len(headers))
        self.tableWidget.setHorizontalHeaderLabels(headers)
        
        # Set column width
        self.tableWidget.setColumnWidth(0, 100)  # Tanggal
        self.tableWidget.setColumnWidth(1, 80)   # NIK
        self.tableWidget.setColumnWidth(2, 150)  # Pegawai
        self.tableWidget.setColumnWidth(3, 120)  # Divisi
        self.tableWidget.setColumnWidth(4, 90)   # Jam Masuk
        self.tableWidget.setColumnWidth(5, 90)   # Jam Keluar
        self.tableWidget.setColumnWidth(6, 120)  # Status
        self.tableWidget.setColumnWidth(7, 100)  # Aksi
        
    def connectButtons(self):
        """Menghubungkan semua tombol"""
        # Sidebar Menu
        if hasattr(self, 'pushButton_16'):
            self.pushButton_16.clicked.connect(self.goToDashboard)
        if hasattr(self, 'pushButton_17'):
            self.pushButton_17.clicked.connect(self.goToPegawai)
        if hasattr(self, 'pushButton_18'):
            self.pushButton_18.clicked.connect(self.goToAbsensi)
        if hasattr(self, 'pushButton_19'):
            self.pushButton_19.clicked.connect(self.goToPenggajian)
        if hasattr(self, 'pushButton_20'):
            self.pushButton_20.clicked.connect(self.goToDivisi)
        if hasattr(self, 'pushButton_21'):
            self.pushButton_21.clicked.connect(self.goToJabatan)
        if hasattr(self, 'pushButton_22'):
            self.pushButton_22.clicked.connect(self.goToShift)
        if hasattr(self, 'pushButton_23'):
            self.pushButton_23.clicked.connect(self.goToJenisCuti)
        if hasattr(self, 'pushButton_24'):
            self.pushButton_24.clicked.connect(self.goToSaldoCuti)
        if hasattr(self, 'pushButton_25'):
            self.pushButton_25.clicked.connect(self.goToCuti)
        if hasattr(self, 'pushButton_26'):
            self.pushButton_26.clicked.connect(self.goToLembur)
        if hasattr(self, 'pushButton_27'):
            self.pushButton_27.clicked.connect(self.goToJadwalShift)
        if hasattr(self, 'pushButton_28'):
            self.pushButton_28.clicked.connect(self.goToLaporan)
        if hasattr(self, 'pushButton_29'):
            self.pushButton_29.clicked.connect(self.goToPengumuman)
        if hasattr(self, 'pushButton_30'):
            self.pushButton_30.clicked.connect(self.goToPengaturan)
        
        # Export buttons
        if hasattr(self, 'pushButton_31'):
            self.pushButton_31.clicked.connect(self.exportToExcel)
        if hasattr(self, 'pushButton_32'):
            self.pushButton_32.clicked.connect(self.exportToPDF)
        
        # Filter button
        if hasattr(self, 'pushButton_33'):
            self.pushButton_33.clicked.connect(self.filterData)
        
        print("✓ Semua tombol Laporan Absensi terhubung")
        
    def loadAbsensiData(self):
        """Load data absensi ke tabel"""
        if not hasattr(self, 'tableWidget'):
            print("⚠ TableWidget tidak ditemukan di UI")
            return
        
        # Data dummy untuk testing
        data_absensi = [
            ["2025-01-19", "EMP001", "Budi Santoso", "IT & Development", "08:00", "17:00", "Hadir Tepat Waktu"],
            ["2025-01-19", "EMP002", "Siti Nurhaliza", "Human Resources", "08:15", "17:05", "Terlambat"],
            ["2025-01-19", "EMP003", "Ahmad Yani", "Finance", "08:00", "17:00", "Hadir Tepat Waktu"],
            ["2025-01-19", "EMP004", "Dewi Lestari", "Marketing", "08:30", "17:00", "Terlambat"],
            ["2025-01-19", "EMP005", "Eko Prasetyo", "Operations", "-", "-", "Izin"],
            ["2025-01-18", "EMP001", "Budi Santoso", "IT & Development", "08:00", "17:00", "Hadir Tepat Waktu"],
            ["2025-01-18", "EMP002", "Siti Nurhaliza", "Human Resources", "08:00", "17:00", "Hadir Tepat Waktu"],
            ["2025-01-18", "EMP003", "Ahmad Yani", "Finance", "-", "-", "Sakit"],
            ["2025-01-18", "EMP004", "Dewi Lestari", "Marketing", "08:00", "17:00", "Hadir Tepat Waktu"],
            ["2025-01-18", "EMP005", "Eko Prasetyo", "Operations", "-", "-", "Alpha"],
        ]
        
        self.tableWidget.setRowCount(len(data_absensi))
        
        for row, data in enumerate(data_absensi):
            for col, value in enumerate(data):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignCenter)
                
                # Warna untuk status
                if col == 6:  # Kolom Status
                    if value == "Hadir Tepat Waktu":
                        item.setBackground(Qt.green)
                    elif value == "Terlambat":
                        item.setBackground(Qt.yellow)
                    elif value == "Izin":
                        item.setBackground(Qt.cyan)
                    elif value == "Sakit":
                        item.setBackground(Qt.blue)
                    elif value == "Alpha":
                        item.setBackground(Qt.red)
                
                self.tableWidget.setItem(row, col, item)
            
            # Tambah tombol Edit di kolom Aksi
            btn_edit = QPushButton("Detail")
            btn_edit.setStyleSheet("background-color: #5555ff; color: white;")
            btn_edit.clicked.connect(lambda checked, r=row: self.detailAbsensi(r))
            self.tableWidget.setCellWidget(row, 7, btn_edit)
        
        print(f"✓ Data absensi dimuat: {len(data_absensi)} records")
    
    def updateStatistik(self):
        """Update statistik absensi"""
        # Statistik dummy
        total_hari = 20
        hadir_tepat = 85
        terlambat = 10
        tanpa_ket = 5
        
        # Update label statistik jika ada
        # Karena label ada di dalam frame, kita perlu mencarinya
        frames = self.findChildren(QtWidgets.QFrame)
        
        for frame in frames:
            labels = frame.findChildren(QtWidgets.QLabel)
            for label in labels:
                if "Total Hari Kerja" in label.text():
                    # Cari label angka di frame yang sama
                    parent = label.parent()
                    if parent:
                        # Buat label baru untuk angka jika belum ada
                        number_label = parent.findChild(QtWidgets.QLabel, "number_label")
                        if not number_label:
                            number_label = QtWidgets.QLabel(str(total_hari), parent)
                            number_label.setObjectName("number_label")
                            number_label.setGeometry(10, 40, 100, 20)
                            number_label.setStyleSheet("font-size: 18pt; font-weight: bold;")
                        else:
                            number_label.setText(str(total_hari))
                
                elif "Hadir Tepat Waktu" in label.text():
                    parent = label.parent()
                    if parent:
                        number_label = parent.findChild(QtWidgets.QLabel, "hadir_label")
                        if not number_label:
                            number_label = QtWidgets.QLabel(f"{hadir_tepat}%", parent)
                            number_label.setObjectName("hadir_label")
                            number_label.setGeometry(20, 40, 100, 20)
                            number_label.setStyleSheet("font-size: 18pt; font-weight: bold; color: green;")
                        else:
                            number_label.setText(f"{hadir_tepat}%")
                
                elif "Terlambat" in label.text():
                    parent = label.parent()
                    if parent:
                        number_label = parent.findChild(QtWidgets.QLabel, "terlambat_label")
                        if not number_label:
                            number_label = QtWidgets.QLabel(f"{terlambat}%", parent)
                            number_label.setObjectName("terlambat_label")
                            number_label.setGeometry(20, 40, 100, 20)
                            number_label.setStyleSheet("font-size: 18pt; font-weight: bold; color: orange;")
                        else:
                            number_label.setText(f"{terlambat}%")
                
                elif "Tanpa Keterangan" in label.text():
                    parent = label.parent()
                    if parent:
                        number_label = parent.findChild(QtWidgets.QLabel, "alpha_label")
                        if not number_label:
                            number_label = QtWidgets.QLabel(f"{tanpa_ket}%", parent)
                            number_label.setObjectName("alpha_label")
                            number_label.setGeometry(10, 40, 100, 20)
                            number_label.setStyleSheet("font-size: 18pt; font-weight: bold; color: red;")
                        else:
                            number_label.setText(f"{tanpa_ket}%")
    
    def filterData(self):
        """Filter data absensi berdasarkan kriteria"""
        tanggal_awal = self.dateEdit.date().toString("yyyy-MM-dd") if hasattr(self, 'dateEdit') else ""
        tanggal_akhir = self.dateEdit_2.date().toString("yyyy-MM-dd") if hasattr(self, 'dateEdit_2') else ""
        status = self.comboBox.currentText() if hasattr(self, 'comboBox') else "Semua Status"
        divisi = self.comboBox_2.currentText() if hasattr(self, 'comboBox_2') else "Semua Divisi"
        keyword = self.lineEdit.text() if hasattr(self, 'lineEdit') else ""
        
        QMessageBox.information(
            self,
            "Filter Data",
            f"Filter diterapkan:\n\n"
            f"Periode: {tanggal_awal} s/d {tanggal_akhir}\n"
            f"Status: {status}\n"
            f"Divisi: {divisi}\n"
            f"Keyword: {keyword}"
        )
        
        # Reload data dengan filter
        self.loadAbsensiData()
        print(f"Filter: {tanggal_awal} - {tanggal_akhir}, Status: {status}, Divisi: {divisi}")
    
    def detailAbsensi(self, row):
        """Tampilkan detail absensi"""
        if hasattr(self, 'tableWidget'):
            pegawai = self.tableWidget.item(row, 2).text()
            tanggal = self.tableWidget.item(row, 0).text()
            status = self.tableWidget.item(row, 6).text()
            
            QMessageBox.information(
                self,
                "Detail Absensi",
                f"Detail Absensi Pegawai:\n\n"
                f"Nama: {pegawai}\n"
                f"Tanggal: {tanggal}\n"
                f"Status: {status}\n\n"
                f"Fitur detail lengkap akan ditampilkan di sini."
            )
    
    def exportToExcel(self):
        """Export data ke Excel"""
        QMessageBox.information(
            self,
            "Export Excel",
            "Data absensi akan diekspor ke format Excel (.xlsx)\n\n"
            "File akan disimpan di folder Downloads"
        )
        print("Export to Excel clicked")
    
    def exportToPDF(self):
        """Export data ke PDF"""
        QMessageBox.information(
            self,
            "Export PDF",
            "Data absensi akan diekspor ke format PDF\n\n"
            "File akan disimpan di folder Downloads"
        )
        print("Export to PDF clicked")
    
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
        """Menu Absensi (halaman saat ini)"""
        print(f"{self.user_data.get('nama')} - Sudah di halaman Laporan Absensi")
        QMessageBox.information(
            self, 
            "Laporan Absensi", 
            "Anda sudah berada di halaman Laporan Absensi"
        )
    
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
        """Navigasi ke menu Jenis Cuti"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Jenis Cuti")
        if self.dashboard_admin:
            self.dashboard_admin.openJenisCuti()
            self.close()
        else:
            QMessageBox.information(self, "Jenis Cuti", "Menu Jenis Cuti")
    
    def goToSaldoCuti(self):
        """Navigasi ke menu Saldo Cuti"""
        print(f"{self.user_data.get('nama')} - Navigasi ke Saldo Cuti")
        if self.dashboard_admin:
            self.dashboard_admin.openSaldoCuti()
            self.close()
        else:
            QMessageBox.information(self, "Saldo Cuti", "Menu Saldo Cuti")
    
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
            QMessageBox.information(self, "Jadwal Shift", "Menu Jadwal Shift")
    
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
    
    window = LaporanAbsensiWindow(dummy_user)
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()