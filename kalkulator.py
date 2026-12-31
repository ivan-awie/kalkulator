"""Kalkulator ekspresi matematika tanpa eval()."""

import re

TOKEN_PATTERN = re.compile(r"\d+(?:\.\d*)?|\.\d+|[()+\-*/^]")


def tokenisasi(ekspresi):
    ekspresi = ekspresi.replace(" ", "")
    token = TOKEN_PATTERN.findall(ekspresi)
    if "".join(token) != ekspresi:
        raise ValueError("Ada karakter yang tidak dikenali dalam ekspresi.")
    if not token:
        raise ValueError("Ekspresi tidak boleh kosong.")
    return token


def ke_notasi_postfix(token):
    keluaran = []
    operator = []
    prioritas = {"+": 1, "-": 1, "*": 2, "/": 2, "u+": 3, "u-": 3, "^": 4}
    right_associative = {"^", "u+", "u-"}
    menunggu_operand = True

    for item in token:
        if re.fullmatch(r"\d+(?:\.\d*)?|\.\d+", item):
            if not menunggu_operand:
                raise ValueError("Dua angka tidak boleh berdampingan tanpa operator.")
            keluaran.append(float(item))
            menunggu_operand = False
        elif item == "(":
            if not menunggu_operand:
                raise ValueError("Tambahkan operator sebelum tanda kurung buka.")
            operator.append(item)
            menunggu_operand = True
        elif item == ")":
            if menunggu_operand:
                raise ValueError("Isi tanda kurung kosong atau ekspresi tidak lengkap.")
            while operator and operator[-1] != "(":
                keluaran.append(operator.pop())
            if not operator:
                raise ValueError("Tanda kurung tutup tidak memiliki pasangan.")
            operator.pop()
            menunggu_operand = False
        else:
            if item in ("+", "-") and menunggu_operand:
                op = "u+" if item == "+" else "u-"
            else:
                if menunggu_operand:
                    raise ValueError("Operator membutuhkan angka sebelumnya.")
                op = item

            # Operator unary (+/- di depan angka) tidak boleh langsung
            # mengeluarkan operator pangkat yang sedang menunggu operand kanan.
            # Ini membuat ekspresi 2^-2 terbaca sebagai 2^(-2), sedangkan
            # -2^2 tetap dibaca sebagai -(2^2).
            while op not in ("u+", "u-") and operator and operator[-1] != "(":
                top = operator[-1]
                if (prioritas[top] > prioritas[op] or
                    (prioritas[top] == prioritas[op] and op not in right_associative)):
                    keluaran.append(operator.pop())
                else:
                    break
            operator.append(op)
            menunggu_operand = True

    if menunggu_operand:
        raise ValueError("Ekspresi berakhir dengan operator atau tidak lengkap.")

    while operator:
        op = operator.pop()
        if op == "(":
            raise ValueError("Tanda kurung buka belum ditutup.")
        keluaran.append(op)
    return keluaran


def hitung_postfix(postfix):
    angka = []
    for item in postfix:
        if isinstance(item, float):
            angka.append(item)
        elif item in ("u+", "u-"):
            if not angka:
                raise ValueError("Operator tanda tidak memiliki angka.")
            nilai = angka.pop()
            angka.append(nilai if item == "u+" else -nilai)
        else:
            if len(angka) < 2:
                raise ValueError("Susunan angka dan operator tidak valid.")
            kanan, kiri = angka.pop(), angka.pop()
            if item == "+":
                hasil = kiri + kanan
            elif item == "-":
                hasil = kiri - kanan
            elif item == "*":
                hasil = kiri * kanan
            elif item == "/":
                if kanan == 0:
                    raise ZeroDivisionError("Tidak bisa membagi dengan nol.")
                hasil = kiri / kanan
            elif item == "^":
                hasil = kiri ** kanan
            else:
                raise ValueError(f"Operator tidak dikenal: {item}")
            angka.append(hasil)

    if len(angka) != 1:
        raise ValueError("Ekspresi tidak lengkap atau susunannya salah.")
    return angka[0]


def kalkulator(ekspresi):
    hasil = hitung_postfix(ke_notasi_postfix(tokenisasi(ekspresi)))
    import math
    if isinstance(hasil, complex) or not math.isfinite(hasil):
        raise ValueError("Hasil perhitungan tidak berupa bilangan real yang terbatas.")
    return hasil


if __name__ == "__main__":
    print("=== KALKULATOR EKSPRESI PYTHON ===")
    print("Gunakan +, -, *, /, ^, dan tanda kurung.")
    print("Ketik 'keluar' untuk menghentikan program.")
    while True:
        masukan = input("\nMasukkan perhitungan: ").strip()
        if masukan.lower() in ("keluar", "kembali", "q"):
            break
        try:
            print("Hasil =", kalkulator(masukan))
        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print("Kesalahan:", error)
