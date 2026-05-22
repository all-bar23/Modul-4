print("--- Program Hitung Nilai Akhir ---")
uts = float(input("Masukkan nilai UTS (25%): "))
uas = float(input("Masukkan nilai UAS (35%): "))
tugas1 = float(input("Masukkan nilai Tugas 1 (20%): "))
tugas2 = float(input("Masukkan nilai Tugas 2 (10%): "))
quiz = float(input("Masukkan nilai Quiz (10%): "))

# Proses perhitungan bobot nilai
nilai_akhir = (uts * 0.25) + (uas * 0.35) + (tugas1 * 0.20) + (tugas2 * 0.10) + (quiz * 0.10)

print("\n=== Hasil Akhir ===")
print("Nilai Akhir Anda adalah:", nilai_akhir)