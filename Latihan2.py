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
    return sum(data.values())/len(data)
