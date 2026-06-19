print("\nNama: Rifka Aulia Putri")
print("NIM: 552010125015")
print("Prodi: Teknik Informatika")
print('semester: 2')
print('Tugas: Implementasi File Processing dan Parsinng data Teks')
print('Materi: Membaca da parsing file')
print('Pertemuan 11')
print('=========================')


def nilai_tertinggi(data):
    nim = max(data, key=data.get)
    return nim, data[nim]


def nilai_terendah(data):
    nim = min(data, key=data.get)
    return nim, data[nim]