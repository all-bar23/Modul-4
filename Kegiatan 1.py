nama = input("Masukkan nama mahasiswa: ")
nim = input("Masukkan nim mahasiswa: ")
prodi = input("Masukkan program studi mahasiswa: ")

print("\n===Data Mahasiswa===")
print("Nama =", nama)
print("NIM =", nim)
print("Program Studi =", prodi)
print(" ")

# Perbaikan format string yang salah di modul:
print("Selamat Datang %s, %s" % (nama, nim))
print("Anda merupakan mahasiswa program studi %s dengan NIM %s" % (prodi, nim))