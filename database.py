import mysql.connector
from mysql.connector import Error
from PyQt5.QtWidgets import QMessageBox

class Database:
    """Class untuk koneksi dan operasi database"""
    
    def __init__(self):
        self.host = "127.0.0.1"
        self.user = "root"
        self.password = ""  # Sesuaikan dengan password MySQL Anda
        self.database = "abseni_pegawai"
        self.connection = None
        
    def connect(self):
        """Membuat koneksi ke database"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                print("Koneksi ke database berhasil!")
                return True
        except Error as e:
            print(f"Error saat koneksi ke database: {e}")
            return False
    
    def disconnect(self):
        """Menutup koneksi database"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Koneksi database ditutup")
    
    def execute_query(self, query, params=None):
        """Eksekusi query (INSERT, UPDATE, DELETE)"""
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            return True
        except Error as e:
            print(f"Error execute query: {e}")
            return False
        finally:
            cursor.close()
    
    def fetch_all(self, query, params=None):
        """Mengambil semua data dari query SELECT"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchall()
            return result
        except Error as e:
            print(f"Error fetch data: {e}")
            return []
        finally:
            cursor.close()
    
    def fetch_one(self, query, params=None):
        """Mengambil satu data dari query SELECT"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchone()
            return result
        except Error as e:
            print(f"Error fetch data: {e}")
            return None
        finally:
            cursor.close()

# Fungsi-fungsi untuk operasi database spesifik

def login_user(username, password, level):
    """Validasi login user dari database"""
    db = Database()
    if not db.connect():
        return None
    
    query = """
        SELECT * FROM pegawai 
        WHERE username = %s AND password = %s AND level = %s
    """
    result = db.fetch_one(query, (username, password, level))
    db.disconnect()
    return result

def get_pegawai_by_id(pegawai_id):
    """Mengambil data pegawai berdasarkan ID"""
    db = Database()
    if not db.connect():
        return None
    
    query = "SELECT * FROM pegawai WHERE id = %s"
    result = db.fetch_one(query, (pegawai_id,))
    db.disconnect()
    return result

def get_all_pegawai():
    """Mengambil semua data pegawai"""
    db = Database()
    if not db.connect():
        return []
    
    query = "SELECT * FROM pegawai ORDER BY nama"
    result = db.fetch_all(query)
    db.disconnect()
    return result

def insert_absensi(pegawai_id, tanggal, jam_masuk, jam_keluar=None, status='Hadir'):
    """Menambah data absensi"""
    db = Database()
    if not db.connect():
        return False
    
    query = """
        INSERT INTO absensi (pegawai_id, tanggal, jam_masuk, jam_keluar, status)
        VALUES (%s, %s, %s, %s, %s)
    """
    result = db.execute_query(query, (pegawai_id, tanggal, jam_masuk, jam_keluar, status))
    db.disconnect()
    return result

def update_absensi_keluar(absensi_id, jam_keluar):
    """Update jam keluar pada absensi"""
    db = Database()
    if not db.connect():
        return False
    
    query = "UPDATE absensi SET jam_keluar = %s WHERE id = %s"
    result = db.execute_query(query, (jam_keluar, absensi_id))
    db.disconnect()
    return result

def get_absensi_today(pegawai_id, tanggal):
    """Cek absensi hari ini"""
    db = Database()
    if not db.connect():
        return None
    
    query = """
        SELECT * FROM absensi 
        WHERE pegawai_id = %s AND tanggal = %s
    """
    result = db.fetch_one(query, (pegawai_id, tanggal))
    db.disconnect()
    return result

def get_absensi_history(pegawai_id, limit=30):
    """Mengambil riwayat absensi pegawai"""
    db = Database()
    if not db.connect():
        return []
    
    query = """
        SELECT * FROM absensi 
        WHERE pegawai_id = %s 
        ORDER BY tanggal DESC, jam_masuk DESC
        LIMIT %s
    """
    result = db.fetch_all(query, (pegawai_id, limit))
    db.disconnect()
    return result

def insert_cuti(pegawai_id, jenis_cuti_id, tanggal_mulai, tanggal_selesai, alasan, status='Pending'):
    """Menambah pengajuan cuti"""
    db = Database()
    if not db.connect():
        return False
    
    query = """
        INSERT INTO cuti (pegawai_id, jenis_cuti_id, tanggal_mulai, tanggal_selesai, alasan, status)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    result = db.execute_query(query, (pegawai_id, jenis_cuti_id, tanggal_mulai, tanggal_selesai, alasan, status))
    db.disconnect()
    return result

def get_all_divisi():
    """Mengambil semua data divisi"""
    db = Database()
    if not db.connect():
        return []
    
    query = "SELECT * FROM divisi ORDER BY nama_divisi"
    result = db.fetch_all(query)
    db.disconnect()
    return result

def get_all_jabatan():
    """Mengambil semua data jabatan"""
    db = Database()
    if not db.connect():
        return []
    
    query = "SELECT * FROM jabatan ORDER BY nama_jabatan"
    result = db.fetch_all(query)
    db.disconnect()
    return result

def get_all_shift():
    """Mengambil semua data shift"""
    db = Database()
    if not db.connect():
        return []
    
    query = "SELECT * FROM shift ORDER BY nama_shift"
    result = db.fetch_all(query)
    db.disconnect()
    return result

def get_jadwal_shift_pegawai(pegawai_id, tanggal):
    """Mengambil jadwal shift pegawai pada tanggal tertentu"""
    db = Database()
    if not db.connect():
        return None
    
    query = """
        SELECT js.*, s.nama_shift, s.jam_masuk, s.jam_keluar
        FROM jadwal_shift js
        JOIN shift s ON js.shift_id = s.id
        WHERE js.pegawai_id = %s AND js.tanggal = %s
    """
    result = db.fetch_one(query, (pegawai_id, tanggal))
    db.disconnect()
    return result

# Test koneksi database
if __name__ == "__main__":
    db = Database()
    if db.connect():
        print("Test koneksi database berhasil!")
        
        # Test query
        pegawai = db.fetch_all("SELECT * FROM pegawai LIMIT 5")
        print(f"\nJumlah pegawai (5 teratas): {len(pegawai)}")
        for p in pegawai:
            print(f"- {p}")
        
        db.disconnect()
    else:
        print("Test koneksi database gagal!")