print("\nNama: Rifka Aulia Putri")
print("NIM: 552010125015")
print("Prodi: Teknik Informatika")
print('semester: 2')
print('Tugas: Implementasi File Processing dan Parsinng data Teks')
print('Materi: Menghitung rata rata')
print('Pertemuan 11')
print('=========================')

def hitung_rata(data):
    if len(data) == 0:
        return 0

    return sum(data.values()) / len(data)


# Uji program
data = {'A001': 80.0, 'A002': 75.0, 'A003': 90.0, 'A004': 85.0}

rata = hitung_rata(data)
print("Rata-rata =", rata)