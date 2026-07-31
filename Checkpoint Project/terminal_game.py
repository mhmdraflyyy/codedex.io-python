import time
import sys


def ketik_cerita(teks):
    for huruf in teks:
        sys.stdout.write(huruf)
        sys.stdout.flush()  # Memaksa teks langsung muncul
        time.sleep(0.05)    # Jeda 0.05 detik per huruf
    print()                 # Membuat baris baru di akhir cerita

ketik_cerita("🌙 Midnight Hotel")
ketik_cerita("Kamu berusia 22 tahun dan baru saja diterima bekerja sebagai resepsionis malam di sebuah hotel tua bernama Hotel Erina. Sebelum pemilik pergi, ia hanya berkata:")
time.sleep(1.5)
ketik_cerita("'Jangan pernah membuka kamar 313 setelah tengah malam.'")
time.sleep(1.5)
ketik_cerita("Jam menunjukkan pukul 23.55. Hujan turun deras.")
time.sleep(1.5)
ketik_cerita("Tiba-tiba listrik berkedip.")
time.sleep(1.5)
ketik_cerita('''choice:
1. Memeriksa panel listrik.
2. Tetap di meja resepsionis.''')
pilihan_pertama = int(input("Enter your choice: "))
if pilihan_pertama == 1:
    ketik_cerita("Kamu menemukan lorong yang gelap.")
    time.sleep(1.5)
    ketik_cerita("Di ujung lorong ada dua pintu.")
    ketik_cerita('''choice:
1. Masuk ke ruang mesin.
2. Masuk ke ruang penyimpanan.''')
    pilihan_kedua = int(input("Enter your choice: "))
    if pilihan_kedua == 1:
        ketik_cerita("Mesin ternyata normal.")
        time.sleep(1.5)
        ketik_cerita("Namun terdengar suara langkah kaki dari belakang.")
        time.sleep(1.5)
        ketik_cerita('''Choice:
1. Berbalik.
2. Berlari kembali ke lobi.''')
        pilihan_keenam = int(input("Enter your choice: "))
        if pilihan_keenam == 1:
            ketik_cerita("Kamu perlahan membalikkan badan.")
            ketik_cerita("Di hadapanmu berdiri seorang petugas kebersihan tua dengan wajah pucat.")
            ketik_cerita("Ia berbisik,")
            time.sleep(1.5)
            ketik_cerita("'Kalau ingin selamat, jangan pernah percaya tamu yang datang setelah tengah malam.'")
            ketik_cerita("Ia kemudian menyodorkan sebuah kartu akses berwarna merah.")
            ketik_cerita('''Choice
1. Terima kartu akses.
2. Tolak dan kembali ke lobi.''')
            pilihan_ketujuh = int(input("Enter your choice: "))
            if pilihan_ketujuh == 1:
                ketik_cerita("Petugas itu menghilang begitu saja.")
                time.sleep(1.5)
                ketik_cerita("Saat melihat kartu tersebut, tertulis:")
                ketik_cerita("Basement Access")
                time.sleep(1.5)
                ketik_cerita("Di ujung lorong kini ada pintu yang sebelumnya tidak ada.")
                ketik_cerita('''Choice
1. Masuk ke ruang bawah tanah.
2. Kembali ke lobi.''')
                pilihan_kedelapan = int(input("Enter your choice: "))
                if pilihan_kedelapan == 1:
                    ketik_cerita("Ruangan dipenuhi arsip tua.")
                    ketik_cerita("Kamu menemukan buku harian pemilik hotel.")
                    ketik_cerita("Di halaman terakhir tertulis:")
                    time.sleep(1.5)
                    ketik_cerita("Kamar 313 bukan untuk tamu... melainkan untuk mengurung sesuatu.")
                    ketik_cerita("Tiba-tiba terdengar suara pintu terbuka dari lantai atas.")
                    time.sleep(1.5)
                    ketik_cerita("ENDING: Kamu berhasil mengetahui rahasia hotel.")
    elif pilihan_kedua == 2:
        ketik_cerita("Kamu menemukan kunci tua bertuliskan 313.")
        time.sleep(1.5)
        ketik_cerita('''
1. Ambil kuncinya.
2. Tinggalkan.''')
        
elif pilihan_pertama == 2:
    ketik_cerita("Seorang tamu misterius datang memakai jas hitam.")
    time.sleep(1.5)
    ketik_cerita("Ia berkata...")
    time.sleep(1.5)
    ketik_cerita("Saya sudah memesan kamar 313.")
    time.sleep(1.5)
    ketik_cerita("Kamu tahu kamar itu seharusnya kosong.")
    ketik_cerita('''Choice:
1. Berikan kuncinya.
2. Tolak permintaannya.''')
    pilihan_ketiga = int(input("Enter your choice: "))
    if pilihan_ketiga == 1:
        ketik_cerita("Beberapa menit kemudian...")
        time.sleep(1.5)
        ketik_cerita("Lift berhenti sendiri di lantai tiga.")
        time.sleep(1.5)
        ketik_cerita("Lalu terdengar suara telepon.")
        time.sleep(1.5)
        ketik_cerita('''Choice:
1. Angkat telepon.
2. Abaikan.''')
        pilihan_keempat = int(input("Enter your choice: "))
    if pilihan_ketiga == 2:
        ketik_cerita("Pria itu hanya tersenyum.")
        ketik_cerita("Lalu menghilang.")
        time.sleep(1.5)
        ketik_cerita("Di meja resepsionis muncul secarik surat.")
        ketik_cerita('''Enter your choice: 
1. Baca surat.
2. Buang surat.''')
        pilihan_kelima = int(input("Enter your choice: "))
