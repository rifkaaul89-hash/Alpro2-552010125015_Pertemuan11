print("\nNama: Rifka Aulia Putri")
print("NIM: 552010125015")
print("Prodi: Teknik Informatika")
print('semester: 2')
print('Tugas: Implementasi File Processing dan Parsinng data Teks')
print('Materi: Membaca da parsing file')
print('Pertemuan 11')
print('=========================')


def baca_file(nama_file):
    data = {}

    try:
        with open(nama_file, "r") as file:
            for baris in file:
                try:
                    nim, nilai = baris.strip().split(",")
                    data[nim] = float(nilai)
                except ValueError:
                    print("Format salah:", baris.strip())

    except FileNotFoundError:
        print("File tidak ditemukan.")

    return data