class AkunBank:
    def __init__(self, nama_depan, nama_belakang, id_akun, jenis_akun, pin, saldo):
        self.nama_depan = nama_depan
        self.nama_belakang = nama_belakang
        self.id_akun = id_akun
        self.jenis_akun = jenis_akun
        self.pin = pin
        self.saldo = saldo

    def setor_tunai(self, jumlah):
        self.saldo += jumlah
        return self.saldo

    def tarik_tunai(self, jumlah):
        if jumlah > self.saldo:
            print("Saldo tidak cukup!")
            return 0
        else:
            self.saldo -= jumlah
            return jumlah

    def tampilkan_saldo(self):
        print('Saldo Saat Ini = ', self.saldo)

# Membuat akun baru
akun_saya = AkunBank("Andi", "Wara", 1001, "tabungan", 1234, 500)

# Setor uang 96
akun_saya.setor_tunai(96)

# Tarik uang 25
akun_saya.pull_tunai = akun_saya.tarik_tunai(25)

# Tampilkan saldo akhir
akun_saya.tampilkan_saldo()
