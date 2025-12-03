class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.mahasiswa = []
    
    def tambah_mahasiswa(self, mhs):
        self.mahasiswa.append(mhs)
    
    def daftar_mahasiswa(self):
        return [m.nama for m in self.mahasiswa]

    # --- METHOD BARU: jumlah_mahasiswa() ---
    def jumlah_mahasiswa(self):
        """Mengembalikan jumlah total mahasiswa yang terdaftar dalam mata kuliah ini."""
        return len(self.mahasiswa)
    # ----------------------------------------

class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        
# # Contoh penggunaan
if __name__ == "__main__":
    mk = MataKuliah("TI101", "Pemrograman Dasar")
    
    # # Contoh Mahasiswa
    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    
    mk.tambah_mahasiswa(m1)
    mk.tambah_mahasiswa(m2)
    
    print(f"Daftar Mahasiswa: {mk.daftar_mahasiswa()}")
    
    # Memanggil method baru
    print(f"Jumlah Mahasiswa: {mk.jumlah_mahasiswa()}") # Output: 2