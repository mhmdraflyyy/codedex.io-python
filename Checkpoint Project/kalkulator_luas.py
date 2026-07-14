import math

while True:
    print('''=== Kalkulator Luas ===
    1. Persegi
    2. Persegi Panjang
    3. Segitiga
    4. Lingkaran
    5. quit''')
    pilihan = int(input("Masukkan pilihan: "))
    if pilihan == 1:
        print("=== Persegi ===")
        sisi = int(input("masukkan sisi: "))
        luas_persegi = sisi ** 2
        print(f"Luas Persegi adalah {luas_persegi}\n")
    elif pilihan == 2:
        print("=== Persegi Panjang ===")
        panjang = int(input("masukkan panjang: "))
        lebar = int(input("masukkan lebar: "))
        luas_persegi_panjang = panjang * lebar
        print(f"Luas Persegi Panjang adalah {luas_persegi_panjang}\n")
    elif pilihan == 3:
        print("=== Segitiga ===")
        alas = int(input("Masukkan Alas: "))
        tinggi = int(input("Masukkan Tinggi: "))
        luas_segitiga = (alas * tinggi) / 2
        print(f"Luas Segitiga adalah {luas_segitiga}\n")
    elif pilihan == 4:
        print("=== Lingkaran ===")
        jari_jari = float(input("Masukkan Jari-Jari: "))
        luas_lingkaran = math.pi * (jari_jari ** 2)
        print(f"Luas Lingkaran adalah {luas_lingkaran}\n")
    elif pilihan == 5:
        print("Terimakasih Telah Berkunjung")
        break
    else:
        print("Pilihan Tidak Valid")
