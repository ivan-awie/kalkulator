"""Perhitungan luas dan keliling bangun datar."""

import math


def angka_positif(pesan):
    while True:
        teks = input(pesan).strip().replace(",", ".")
        try:
            nilai = float(teks)
            if not math.isfinite(nilai) or nilai <= 0:
                print("Nilai harus berupa angka lebih besar dari 0.")
                continue
            return nilai
        except ValueError:
            print("Input tidak valid. Masukkan angka, misalnya 12 atau 12.5.")


def persegi():
    s = angka_positif("Masukkan panjang sisi persegi: ")
    luas, keliling = s ** 2, 4 * s
    print(f"Persegi: luas = {luas:g}, keliling = {keliling:g}.")


def persegi_panjang():
    p = angka_positif("Masukkan panjang persegi panjang: ")
    l = angka_positif("Masukkan lebar persegi panjang: ")
    luas, keliling = p * l, 2 * (p + l)
    print(f"Persegi panjang: luas = {luas:g}, keliling = {keliling:g}.")


def segitiga():
    bentuk = input(
        "Jenis segitiga (1 sama sisi, 2 sama kaki, 3 sembarang): "
    ).strip().lower()

    if bentuk in ("1", "sama sisi"):
        a = angka_positif("Masukkan panjang sisi: ")
        luas = math.sqrt(3) / 4 * a ** 2
        keliling = 3 * a
    elif bentuk in ("2", "sama kaki"):
        a = angka_positif("Masukkan panjang kedua sisi sama: ")
        b = angka_positif("Masukkan panjang alas: ")
        if b >= 2 * a:
            raise ValueError("Alas harus lebih pendek daripada jumlah dua sisi sama (2 × sisi).")
        tinggi = math.sqrt(a ** 2 - (b / 2) ** 2)
        luas = b * tinggi / 2
        keliling = 2 * a + b
    elif bentuk in ("3", "sembarang"):
        a = angka_positif("Masukkan sisi pertama: ")
        b = angka_positif("Masukkan sisi kedua: ")
        c = angka_positif("Masukkan sisi ketiga: ")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Ketiga sisi tidak memenuhi syarat segitiga.")
        semi = (a + b + c) / 2
        luas = math.sqrt(semi * (semi-a) * (semi-b) * (semi-c))
        keliling = a + b + c
    else:
        raise ValueError("Jenis segitiga tidak valid.")

    print(f"Segitiga: luas = {luas:g}, keliling = {keliling:g}.")


def lingkaran():
    pilihan = input("Masukkan jari-jari (r) atau diameter (d): ").strip().lower()
    if pilihan == "r":
        r = angka_positif("Masukkan jari-jari lingkaran: ")
    elif pilihan == "d":
        diameter = angka_positif("Masukkan diameter lingkaran: ")
        r = diameter / 2
    else:
        raise ValueError("Pilihan harus 'r' atau 'd'.")

    luas = math.pi * r ** 2
    keliling = 2 * math.pi * r
    print(f"Lingkaran: jari-jari = {r:g}, luas = {luas:g}, keliling = {keliling:g}.")


def jajaran_genjang():
    alas = angka_positif("Masukkan panjang alas: ")
    tinggi = angka_positif("Masukkan tinggi: ")
    sisi = angka_positif("Masukkan panjang sisi miring: ")
    luas, keliling = alas * tinggi, 2 * (alas + sisi)
    print(f"Jajaran genjang: luas = {luas:g}, keliling = {keliling:g}.")


def trapesium():
    a = angka_positif("Masukkan panjang sisi sejajar pertama: ")
    b = angka_positif("Masukkan panjang sisi sejajar kedua: ")
    tinggi = angka_positif("Masukkan tinggi trapesium: ")
    c = angka_positif("Masukkan panjang sisi miring pertama: ")
    d = angka_positif("Masukkan panjang sisi miring kedua: ")
    luas = (a + b) * tinggi / 2
    keliling = a + b + c + d
    print(f"Trapesium: luas = {luas:g}, keliling = {keliling:g}.")


def belah_ketupat():
    d1 = angka_positif("Masukkan diagonal pertama: ")
    d2 = angka_positif("Masukkan diagonal kedua: ")
    sisi = angka_positif("Masukkan panjang sisi: ")
    luas, keliling = d1 * d2 / 2, 4 * sisi
    print(f"Belah ketupat: luas = {luas:g}, keliling = {keliling:g}.")


def layang_layang():
    d1 = angka_positif("Masukkan diagonal pertama: ")
    d2 = angka_positif("Masukkan diagonal kedua: ")
    s1 = angka_positif("Masukkan panjang sisi pertama: ")
    s2 = angka_positif("Masukkan panjang sisi kedua: ")
    luas, keliling = d1 * d2 / 2, 2 * (s1 + s2)
    print(f"Layang-layang: luas = {luas:g}, keliling = {keliling:g}.")


def run():
    menu = {
        "1": ("persegi", persegi),
        "2": ("persegi panjang", persegi_panjang),
        "3": ("segitiga", segitiga),
        "4": ("lingkaran", lingkaran),
        "5": ("jajaran genjang", jajaran_genjang),
        "6": ("trapesium", trapesium),
        "7": ("belah ketupat", belah_ketupat),
        "8": ("layang-layang", layang_layang),
    }
    while True:
        print("\n=== PENGUKURAN BANGUN DATAR ===")
        for nomor, (nama, _) in menu.items():
            print(f"{nomor}. {nama.title()}")
        print("0. Kembali ke menu utama")
        pilihan = input("Pilih bangun datar (0-8): ").strip().lower()
        if pilihan in ("0", "kembali"):
            return
        if pilihan not in menu:
            print("Pilihan tidak valid. Silakan pilih 0 sampai 8.")
            continue
        try:
            menu[pilihan][1]()
        except (ValueError, OverflowError) as error:
            print("Kesalahan:", error)


if __name__ == "__main__":
    run()
