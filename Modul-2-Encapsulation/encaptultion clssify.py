class Student:
    def __init__(self, sid, name, gpa=0.0):
        self.sid = sid          # public
        self.name = name        # public
        self._credits = 0       # protected
        self.__gpa = gpa        # private

    def get_gpa(self):
        return self.__gpa

    def set_gpa(self, value):
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    def add_credits(self, n):
        if n < 0:
            raise ValueError("credits tidak boleh negatif")
        self._credits += n
        
    # --- METHOD BARU: CLASSIFY() ---
    def classify(self):
        """Mengembalikan predikat kelulusan berdasarkan GPA."""
        gpa = self.__gpa
        
        if gpa >= 3.5:
            return "Cum Laude"
        elif gpa >= 2.5:
            return "Good"
        else: # gpa < 2.5
            return "Remedial"
    # --------------------------------

if __name__ == "__main__":
    s = Student("S100", "Ana", 3.1)
    
    # Tes data awal (GPA < 3.5)
    print(f"Nama: {s.name}")
    print(f"GPA Awal: {s.get_gpa()}")
    print(f"Klasifikasi Awal: {s.classify()}") # Output: Good
    print("---")
    
    # Mengubah GPA menjadi Cum Laude (GPAB > 3.5)
    s.set_gpa(3.85)
    print(f"GPA Baru: {s.get_gpa()}")
    print(f"Klasifikasi Baru: {s.classify()}") # Output: Cum Laude
    print("---")
    
    # Mengubah GPA menjadi Remedial (GPA < 2.5)
    s.set_gpa(2.4)
    print(f"GPA Remedial: {s.get_gpa()}")
    print(f"Klasifikasi Remedial: {s.classify()}") # Output: Remedial