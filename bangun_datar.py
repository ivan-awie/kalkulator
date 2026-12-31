"""Tempat pengembangan fitur bangun datar."""

def persegi():
    """Menghitung luas dan keliling persegi."""
    s = float(input("Masukkan panjang sisi persegi: "))
    luas = s ** 2
    keliling = 4 * s
    print(f"persegi dengan sisi {s} memiliki luas {luas} dan keliling {keliling}.")

def persegi_panjang():
    """Menghitung luas dan keliling persegi panjang."""
    p = float(input("Masukkan panjang persegi panjang: "))
    l = float(input("Masukkan lebar persegi panjang: "))
    luas = p * l
    keliling = 2 * (p + l)
    print(f"persegi panjang dengan panjang {p} dan lebar {l} memiliki luas {luas} dan keliling {keliling}.")

def segitiga():
    """Menghitung luas dan keliling segitiga."""
    bentuk = input("Masukkan jenis segitiga \n(1. sama sisi, 2. sama kaki, 3. sembarang): ").strip().lower()
    if bentuk in ("1", "sama sisi"):
        s = float(input("Masukkan panjang sisi segitiga sama sisi: "))
        luas = (3 ** 0.5 / 4) * s ** 2
        keliling = 3 * s
    elif bentuk in ("2", "sama kaki"):
        a = float(input("Masukkan panjang sisi sama kaki: "))
        b = float(input("Masukkan panjang alas segitiga: "))
        luas = (b * (a ** 2 - (b / 2) ** 2) ** 0.5) / 2
        keliling = 2 * a + b
    elif bentuk in ("3", "sembarang"):
        a = float(input("Masukkan panjang sisi pertama: "))
        b = float(input("Masukkan panjang sisi kedua: "))
        c = float(input("Masukkan panjang sisi ketiga: "))
        s = (a + b + c) / 2
        luas = (s * (s - a) * (s - b) * (s - c)) ** 0.5
        keliling = a + b + c
    else:
        print("Jenis segitiga tidak valid.")
        return
    print(f"jenis segitiga = 1. sama sisi, 2. sama kaki, 3. sembarang")
    print(f"Segitiga {bentuk} memiliki luas {luas} dan keliling {keliling}.")

def lingkaran():
    """Menghitung luas dan keliling lingkaran."""
    dr = input("Apakah Anda ingin memasukkan jari-jari (r) atau diameter (d)? ").strip().lower()
    if dr == "r":
        r = float(input("Masukkan jari-jari lingkaran: "))
        return r
    elif dr == "d":
        d = float(input("Masukkan diameter lingkaran: "))
        r = d / 2
        return r
    else:
        print("Pilihan tidak valid. Masukkan 'r' untuk jari-jari atau 'd' untuk diameter.")
        return

    if r % 7 == 0:
        luas = (22 / 7) * r ** 2
        keliling = (22 / 7) * 2 * r
    else:
        luas = 3.14 * r ** 2
        keliling = 2 * 3.14 * r 
    print(f"Lingkaran dengan jari-jari {r} memiliki luas {luas} dan keliling {keliling}.")

def jajaran_genjang():
    """Menghitung luas dan keliling jajaran genjang."""
    A = float(input("Masukkan panjang alas jajaran genjang: "))
    T = float(input("Masukkan tinggi jajaran genjang: "))
    S = float(input("Masukkan panjang sisi miring jajaran genjang: "))
    luas = A * T
    keliling = 2 * (A + S)
    print(f"Jajaran genjang dengan alas {A}, tinggi {T}, dan sisi miring {S} memiliki luas {luas} dan keliling {keliling}.")

def trapesium():
    """Menghitung luas dan keliling trapesium."""
    S1 = float(input("Masukkan panjang sisi alas : "))
    S2 = float(input("Masukkan panjang sisi atap : "))
    T = float(input("Masukkan tinggi trapesium : "))
    S3 = float(input("Masukkan panjang sisi miring pertama : "))
    S4 = float(input("Masukkan panjang sisi miring kedua : "))
    luas = ((S1 + S2) / 2) * T
    keliling = S1 + S2 + S3 + S4
    print(f"Trapesium dengan sisi sejajar {S1} dan {S2}, tinggi {T}, dan sisi miring {S3} dan {S4} memiliki luas {luas} dan keliling {keliling}.")

def belah_ketupat():
    """Menghitung luas dan keliling belah ketupat."""
    D1 = float(input("Masukkan panjang diagonal pertama belah ketupat: "))
    D2 = float(input("Masukkan panjang diagonal kedua belah ketupat: "))
    S = float(input("Masukkan panjang sisi belah ketupat: "))
    luas = (D1 * D2) / 2
    keliling = 4 * S
    print(f"Belah ketupat dengan diagonal {D1} dan {D2}, serta sisi {S} memiliki luas {luas} dan keliling {keliling}.")

def layang_layang():
    """Menghitung luas dan keliling layang-layang."""
    D1 = float(input("Masukkan panjang diagonal pertama layang-layang: "))
    D2 = float(input("Masukkan panjang diagonal kedua layang-layang: "))
    S1 = float(input("Masukkan panjang sisi pertama layang-layang: "))
    S2 = float(input("Masukkan panjang sisi kedua layang-layang: "))
    luas = (D1 * D2) / 2
    keliling = 2 * (S1 + S2)
    print(f"Layang-layang dengan diagonal {D1} dan {D2}, serta sisi {S1} dan {S2} memiliki luas {luas} dan keliling {keliling}.")

def run():
    """Menjalankan fitur bangun datar."""
    A = True
    while A:
        print("=== PENGUKURAN BANGUN DATAR ===")
        print("0. Kembali ke menu utama atau keluar. \n1. persegi \n2. persegi panjang \n3. segitiga \n4. lingkaran \n5. jajaran genjang \n6. trapesium \n7. belah ketupat \n8. layang-layang")
        bangun = input("Pilih bangun datar (1-8): ").strip()
        if bangun == "0" or bangun == "kembali":
            A = False
        elif bangun == "1" or bangun == "persegi":
            persegi()
        elif bangun == "2" or bangun == "persegi panjang":
            persegi_panjang()
        elif bangun == "3" or bangun == "segitiga":     
            segitiga()
        elif bangun == "4" or bangun == "lingkaran":
            lingkaran()
        elif bangun == "5" or bangun == "jajaran genjang":
            jajaran_genjang()
        elif bangun == "6" or bangun == "trapesium":
            trapesium()
        elif bangun == "7" or bangun == "belah ketupat":
            belah_ketupat()
        elif bangun == "8" or bangun == "layang-layang":
            layang_layang()

if __name__ == "__main__":
    run()