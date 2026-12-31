"""Program utama operasi matematika."""

import kalkulator
import ukur_suhu
import bangun_datar
import bangun_ruang


def menu_kalkulator():
    print("\n=== KALKULATOR ===")
    print("Operator: +, -, *, /, ^, dan tanda kurung.")
    print("Ketik 'kembali' untuk kembali ke menu utama.")
    while True:
        ekspresi = input("\nMasukkan perhitungan: ").strip()
        if ekspresi.lower() in ("kembali", "keluar", "q"):
            return
        try:
            print("Hasil =", kalkulator.kalkulator(ekspresi))
        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print("Kesalahan:", error)


def tampilkan_menu():
    print("\n" + "=" * 40)
    print("       PROGRAM OPERASI MATEMATIKA")
    print("=" * 40)
    print("1. Kalkulator")
    print("2. Pengukuran Suhu")
    print("3. Pengukuran Bangun Datar")
    print("4. Pengukuran Bangun Ruang")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih operasi (0-4): ").strip().lower()
        if pilihan == "0":
            print("Program selesai. Terima kasih!")
            return
        if pilihan == "1":
            menu_kalkulator()
        elif pilihan == "2":
            ukur_suhu.run()
        elif pilihan == "3":
            bangun_datar.run()
        elif pilihan == "4":
            bangun_ruang.run()
        else:
            print("Pilihan tidak valid. Silakan pilih angka 0 sampai 4.")


if __name__ == "__main__":
    main()
