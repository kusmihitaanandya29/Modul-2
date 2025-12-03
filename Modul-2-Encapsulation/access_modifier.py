class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        # Public
        self.nim = nim
        self.nama = nama
        
        # Protected (konvensi)
        self._semester = semester
        
        # Private
        self.__ipk = ipk

    # Getter untuk mengakses IPK (private)
    def get_ipk(self):
        return self.__ipk

    # Setter untuk IPK (opsional, tapi ditambahkan agar class lengkap)
    def set_ipk(self, nilai_baru):
        if not (0.0 <= nilai_baru <= 4.0):
            raise ValueError("IPK harus antara 0.0 dan 4.0")
        self.__ipk = nilai_baru

# --- Contoh Penggunaan ---
if __name__ == "__main__":
    # 1. BUAT OBJEK 2 MAHASISWA 🧑‍🎓
    mhs1 = Mahasiswa("23001", "Ainun Zaila", 1, 3.43)
    mhs2 = Mahasiswa("23002", "Helwina Nur Putri", 7, 3.08)
    
    # 2. TAMPILKAN DATA
    
    print("================================")
    print("        DATA MAHASISWA 1        ")
    print("================================")
    # Public
    print(f"NIM:      {mhs1.nim}")
    print(f"Nama:     {mhs1.nama}")
    # Protected (akses langsung)
    print(f"Semester: {mhs1._semester}") 
    # Private (akses via getter)
    print(f"IPK:      {mhs1.get_ipk()}")
    
    print("\n================================")
    print("        DATA MAHASISWA 2        ")
    print("================================")
    # Public
    print(f"NIM:      {mhs2.nim}")
    print(f"Nama:     {mhs2.nama}")
    # Protected (akses langsung)
    print(f"Semester: {mhs2._semester}")
    # Private (akses via getter)
    print(f"IPK:      {mhs2.get_ipk()}")