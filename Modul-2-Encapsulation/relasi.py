# File: relasi.py (Relasi Agregasi dan Komposisi)

class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor

class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []  # agregasi: Nilai dapat berdiri sendiri

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)
        
    # Latihan f: Tambahkan method rata_rata()
    def rata_rata(self):
        if not self.daftar_nilai:
            return 0.0
        
        total_skor = sum(n.skor for n in self.daftar_nilai)
        return total_skor / len(self.daftar_nilai)

class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama

class ProgramStudi:
    def __init__(self, nama: str):
        self.nama = nama
        self.daftar_matakuliah = [] # agregasi
    
    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)

# relasi composition
class Universitas:
    def __init__(self, nama: str):
        self.nama = nama
        self.prodi = [] 
    
    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.prodi.append(prodi)
        return prodi

def report_program(prodi: ProgramStudi, semua_mahasiswa: list):
    print("\n" + "=" * 50)
    print(f"| PROGRAM STUDI: {prodi.nama.upper():<45}|")
    print("=" * 50)
    
    # Latihan d: Tampilkan daftar mata kuliah
    print(f"Daftar Mata Kuliah ({len(prodi.daftar_matakuliah)} MK):")
    print(f"[{', '.join(mk.kode for mk in prodi.daftar_matakuliah)}]")
    
    print("-" * 50)
    print(f"| {'NIM':<8} | {'NAMA':<15} | {'RATA-RATA NILAI PRODI':<20} |")
    print("-" * 50)
    
    for m in semua_mahasiswa:
        # Mencari nilai yang relevan dengan mata kuliah di prodi ini
        relevan = [
            n for n in m.daftar_nilai 
            if any(n.kode_mk == mk.kode for mk in prodi.daftar_matakuliah)
        ]
        
        if relevan:
            # Hitung rata-rata hanya dari mata kuliah prodi ini
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"| {m.nim:<8} | {m.nama:<15} | {round(avg, 2):<20} |")
        else:
            print(f"| {m.nim:<8} | {m.nama:<15} | {'-':<20} |")

    print("-" * 50)


# =========================================================================
# EKSEKUSI PROGRAM & MENGERJAKAN LATIHAN PRAKTIKUM
# =========================================================================

if __name__ == "__main__":
    # Inisialisasi Universitas
    uni = Universitas("Universitas A")

    # a. Tambahkan 2 Program Studi baru (Total 3 Prodi)
    prodi_ti = uni.buat_program("Teknik Informatika") # Prodi yang sudah ada
    prodi_si = uni.buat_program("Sistem Informasi")  # Prodi baru 1
    prodi_dkv = uni.buat_program("Desain Komunikasi Visual") # Prodi baru 2
    
    print("✅ LATIHAN a: 3 Program Studi berhasil dibuat (TI, SI, DKV).")

    # b. Pada masing-masing Program Studi, tambahkan minimal 2 Mata Kuliah.
    mk_ti_1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk_ti_2 = MataKuliah("TI102", "Struktur Data")
    prodi_ti.tambah_matakuliah(mk_ti_1)
    prodi_ti.tambah_matakuliah(mk_ti_2)

    mk_si_1 = MataKuliah("SI301", "Analisis Sistem")
    mk_si_2 = MataKuliah("SI302", "Basis Data")
    prodi_si.tambah_matakuliah(mk_si_1)
    prodi_si.tambah_matakuliah(mk_si_2)
    
    mk_dkv_1 = MataKuliah("DKV501", "Desain Grafis")
    mk_dkv_2 = MataKuliah("DKV502", "Tipografi")
    prodi_dkv.tambah_matakuliah(mk_dkv_1)
    prodi_dkv.tambah_matakuliah(mk_dkv_2)
    
    print("✅ LATIHAN b: Minimal 2 Mata Kuliah ditambahkan ke setiap Prodi.")

    # c. Buat 3 Mahasiswa, lalu buat beberapa objek Nilai dan tambahkan ke mahasiswa
    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")
    m3 = Mahasiswa("23003", "Ahmad")
    semua_mahasiswa = [m1, m2, m3]
    
    # Nilai untuk Budi (TI & SI)
    m1.tambah_nilai(Nilai("TI101", 85)) # TI
    m1.tambah_nilai(Nilai("TI102", 78)) # TI
    m1.tambah_nilai(Nilai("SI301", 90)) # SI
    
    # Nilai untuk Siti (TI & DKV)
    m2.tambah_nilai(Nilai("TI101", 92)) # TI
    m2.tambah_nilai(Nilai("DKV501", 70)) # DKV
    m2.tambah_nilai(Nilai("DKV502", 75)) # DKV
    
    # Nilai untuk Ahmad (SI & DKV)
    m3.tambah_nilai(Nilai("SI301", 88)) # SI
    m3.tambah_nilai(Nilai("SI302", 82)) # SI
    m3.tambah_nilai(Nilai("DKV501", 95)) # DKV
    
    print("✅ LATIHAN c: 3 Mahasiswa dibuat dan diberi nilai.")

    # d. Tampilkan daftar mata kuliah dari setiap Program Studi. 
    # (Sudah terintegrasi dan ditampilkan di awal setiap report_program di Latihan g)

    # e. Tampilkan daftar nilai untuk setiap mahasiswa.
    print("\n" + "=" * 50)
    print("✅ LATIHAN e: Daftar Nilai Setiap Mahasiswa (Rincian)")
    print("=" * 50)
    for m in semua_mahasiswa:
        list_nilai = ', '.join(f"{n.kode_mk}: {n.skor}" for n in m.daftar_nilai)
        print(f"| {m.nama:<15} | Nilai: {list_nilai}")
    
    # f. Tampilkan rata-rata nilai setiap mahasiswa menggunakan method rata_rata()
    print("\n" + "=" * 50)
    print("✅ LATIHAN f: Rata-rata Global Nilai Setiap Mahasiswa")
    print("=" * 50)
    for m in semua_mahasiswa:
        print(f"| {m.nama:<15} | Rata-rata Global: {round(m.rata_rata(), 2)}")
    
    # g. Panggil fungsi report_program untuk setiap Program Studi.
    print("\n" + "#" * 50)
    print("# LATIHAN g: LAPORAN NILAI PER PROGRAM STUDI #")
    print("#" * 50)
    
    report_program(prodi_ti, semua_mahasiswa)
    report_program(prodi_si, semua_mahasiswa)
    report_program(prodi_dkv, semua_mahasiswa)