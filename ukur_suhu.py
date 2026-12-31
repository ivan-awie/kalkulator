"""
KONVERSI SUHU
Format input:
    100 C ke F
    32 f > c
    273.15 K Ke C

Satuan yang didukung: C, F, K (huruf besar/kecil).
Pemisah yang didukung: ke, > (huruf ke tidak peka kapital).
"""

import re

POLA_INPUT = re.compile(
    r"^\s*([+-]?(?:\d+(?:[.,]\d*)?|[.,]\d+))\s*"
    r"([cCfFkK])\s*(?:ke|>)\s*([cCfFkK])\s*$",
    re.IGNORECASE,
)


def ke_celsius(nilai, satuan):
    """Mengubah nilai dari satuan asal menjadi Celsius."""
    satuan = satuan.upper()
    if satuan == "C":
        celsius = nilai
    elif satuan == "F":
        celsius = (nilai - 32) * 5 / 9
    elif satuan == "K":
        celsius = nilai - 273.15
    else:
        raise ValueError("Satuan asal harus C, F, atau K.")

    if celsius < -273.15:
        raise ValueError("Suhu tidak boleh lebih rendah dari nol mutlak (-273.15 °C).")
    return celsius


def dari_celsius(celsius, satuan):
    """Mengubah Celsius menjadi satuan tujuan."""
    satuan = satuan.upper()
    if satuan == "C":
        return celsius
    if satuan == "F":
        return celsius * 9 / 5 + 32
    if satuan == "K":
        return celsius + 273.15
    raise ValueError("Satuan tujuan harus C, F, atau K.")


def konversi_suhu(masukan):
    """Membaca teks input dan mengembalikan (nilai_asal, asal, tujuan, hasil)."""
    cocok = POLA_INPUT.fullmatch(masukan)
    if not cocok:
        raise ValueError(
            "Format salah. Contoh yang benar: 100 C ke F atau 32 f > c."
        )

    angka_teks, asal, tujuan = cocok.groups()
    nilai = float(angka_teks.replace(",", "."))
    asal = asal.upper()
    tujuan = tujuan.upper()

    celsius = ke_celsius(nilai, asal)
    hasil = dari_celsius(celsius, tujuan)
    return nilai, asal, tujuan, hasil


def format_angka(angka):
    """Tampilkan angka tanpa deretan nol desimal yang tidak diperlukan."""
    return f"{angka:.10f}".rstrip("0").rstrip(".") if angka % 1 else str(int(angka))


def run():
    print("\n=== KONVERSI SUHU ===")
    print("Contoh: 100 C ke F")
    print("Bisa juga: 32 f > c atau 273.15 K Ke C")
    print("Satuan: C = Celsius, F = Fahrenheit, K = Kelvin")
    print("Ketik 'kembali' untuk kembali ke menu utama.")

    while True:
        masukan = input("\nMasukkan konversi suhu: ").strip()
        if masukan.lower() in ("kembali", "keluar", "q", "0"):
            return

        try:
            nilai, asal, tujuan, hasil = konversi_suhu(masukan)
            print(
                f"{format_angka(nilai)} °{asal} = "
                f"{format_angka(hasil)} °{tujuan}"
            )
        except (ValueError, OverflowError) as error:
            print("Kesalahan:", error)


if __name__ == "__main__":
    run()
