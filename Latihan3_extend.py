print("\nNama: Rifka Aulia Putri")
print("NIM: 552010125015")
print("Prodi: Teknik Informatika")
print('semester: 2')
print('Tugas: Implementasi File Processing dan Parsinng data Teks')
print('Materi: Menghitung rata rata')
print('Pertemuan 11')
print('=========================')

def simpan_hasil(nama_file, rata):
    with open(nama_file, "w") as file:
        file.write(f"Rata-rata nilai: {rata}\n")


# Uji program
rata = 82.5
simpan_hasil("hasil.txt", rata)

print("Hasil berhasil disimpan.")