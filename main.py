from Latihan1_extend  import baca_file
from Latihan2_extend import hitung_rata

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
        print("Rata-rata:", rata)

        simpan_hasil("hasil.txt", rata)
        print("Hasil disimpan di hasil.txt")


main()