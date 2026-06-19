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
                nim, nilai = baris.strip().split(",")
                data[nim] = float(nilai)

    except FileNotFoundError:
        print("File tidak ditemukan.")

    return data


def hitung_rata(data):
    if len(data) == 0:
        return 0

    return sum(data.values()) / len(data)


def simpan_hasil(nama_file, rata):
    with open(nama_file, "w") as file:
        file.write(f"Rata-rata nilai: {rata}\n")


def main():
    nama_file = input("Masukkan nama file: ")

    data = baca_file(nama_file)

    if data:
        print("Data:", data)

        rata = hitung_rata(data)
        print("Rata-rata =", rata)

        simpan_hasil("hasil.txt", rata)
        print("Hasil disimpan di hasil.txt")


main()