"""Tempat pengembangan fitur bangun ruang."""

def kubus():
    """Menghitung volume dan luas permukaan kubus."""
    S = float(input("Masukkan panjang sisi kubus: "))
    volume = S ** 3
    luas_permukaan = 6 * S ** 2
    print(f"Kubus dengan sisi {S} memiliki volume {volume} dan luas permukaan {luas_permukaan}.")

def balok():
    """Menghitung volume dan luas permukaan balok."""
    P = float(input("Masukkan panjang balok: "))
    L = float(input("Masukkan lebar balok: "))
    T = float(input("Masukkan tinggi balok: "))
    volume = P * L * T
    luas_permukaan = 2 * (P * L + P * T + L * T)
    print(f"Balok dengan panjang {P}, lebar {L}, dan tinggi {T} memiliki volume {volume} dan luas permukaan {luas_permukaan}.")

def tabung():
    """Menghitung volume dan luas permukaan tabung."""
    r = float(input("Masukkan jari-jari tabung: "))
    T = float(input("Masukkan tinggi tabung: "))
    if r % 7 == 0:
        volume = (22 / 7) * r ** 2 * T
        luas_permukaan = 2 * (22 / 7) * r * (r + T)
    else:
        volume = 3.14 * r ** 2 * T
        luas_permukaan = 2 * 3.14 * r * (r + T)
    print(f"Tabung dengan jari-jari {r} dan tinggi {T} memiliki volume {volume} dan luas permukaan {luas_permukaan}.")

def kerucut():
    """Menghitung volume dan luas permukaan kerucut."""
    J = float(input("Masukkan jari-jari kerucut: "))
    T = float(input("Masukkan tinggi kerucut: "))
    if J % 7 == 0:
        volume = (22 / 7) * J ** 2 * T / 3
        luas_permukaan = (22 / 7) * J * (J + ((J ** 2 + T ** 2) ** 0.5))
    else:
        volume = 3.14 * J ** 2 * T / 3
        luas_permukaan = 3.14 * J * (J + ((J ** 2 + T ** 2) ** 0.5))
    print(f"Kerucut dengan jari-jari {J} dan tinggi {T} memiliki volume {volume} dan luas permukaan {luas_permukaan}.")

def bola():
    """Menghitung volume dan luas permukaan bola."""
    r = float(input("Masukkan jari-jari bola: "))
    if r % 7 == 0:
        volume = (4 / 3) * (22 / 7) * r ** 3
        luas_permukaan = 4 * (22 / 7) * r ** 2
    else:
        volume = (4 / 3) * 3.14 * r ** 3
        luas_permukaan = 4 * 3.14 * r ** 2
    print(f"Bola dengan jari-jari {r} memiliki volume {volume} dan luas permukaan {luas_permukaan}.")

def run():
    """Menjalankan fitur bangun ruang."""
    A = True
    while A:
        print("=== PENGUKURAN BANGUN RUANG ===")
        print("0. Kembali ke menu utama atau keluar. \n1. Kubus \n2. Balok \n3. Tabung \n4. Kerucut \n5. Bola")
        bagun = input("Pilih bangun ruang (1-5): ").strip()
        if bagun == "0" or bagun == "kembali":
            A = False
        elif bagun == "1" or bagun == "kubus":
            kubus()
        elif bagun == "2" or bagun == "balok":
            balok()
        elif bagun == "3" or bagun == "tabung":
            tabung()  
        elif bagun == "4" or bagun == "kerucut":
            kerucut()
        elif bagun == "5" or bagun == "bola":
            bola()

if __name__ == "__main__":
    run()