"""Perhitungan volume dan luas permukaan bangun ruang."""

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


def kubus():
    s = angka_positif("Masukkan panjang sisi kubus: ")
    volume, luas = s ** 3, 6 * s ** 2
    print(f"Kubus: volume = {volume:g}, luas permukaan = {luas:g}.")


def balok():
    p = angka_positif("Masukkan panjang balok: ")
    l = angka_positif("Masukkan lebar balok: ")
    t = angka_positif("Masukkan tinggi balok: ")
    volume = p * l * t
    luas = 2 * (p*l + p*t + l*t)
    print(f"Balok: volume = {volume:g}, luas permukaan = {luas:g}.")


def tabung():
    r = angka_positif("Masukkan jari-jari tabung: ")
    t = angka_positif("Masukkan tinggi tabung: ")
    volume = math.pi * r ** 2 * t
    luas = 2 * math.pi * r * (r + t)
    print(f"Tabung: volume = {volume:g}, luas permukaan = {luas:g}.")


def kerucut():
    r = angka_positif("Masukkan jari-jari kerucut: ")
    t = angka_positif("Masukkan tinggi kerucut: ")
    garis_pelukis = math.hypot(r, t)
    volume = math.pi * r ** 2 * t / 3
    luas = math.pi * r * (r + garis_pelukis)
    print(f"Kerucut: volume = {volume:g}, luas permukaan = {luas:g}.")


def bola():
    r = angka_positif("Masukkan jari-jari bola: ")
    volume = 4 / 3 * math.pi * r ** 3
    luas = 4 * math.pi * r ** 2
    print(f"Bola: volume = {volume:g}, luas permukaan = {luas:g}.")


def run():
    menu = {
        "1": ("kubus", kubus),
        "2": ("balok", balok),
        "3": ("tabung", tabung),
        "4": ("kerucut", kerucut),
        "5": ("bola", bola),
    }
    while True:
        print("\n=== PENGUKURAN BANGUN RUANG ===")
        for nomor, (nama, _) in menu.items():
            print(f"{nomor}. {nama.title()}")
        print("0. Kembali ke menu utama")
        pilihan = input("Pilih bangun ruang (0-5): ").strip().lower()
        if pilihan in ("0", "kembali"):
            return
        if pilihan not in menu:
            print("Pilihan tidak valid. Silakan pilih 0 sampai 5.")
            continue
        try:
            menu[pilihan][1]()
        except (ValueError, OverflowError) as error:
            print("Kesalahan:", error)


if __name__ == "__main__":
    run()
