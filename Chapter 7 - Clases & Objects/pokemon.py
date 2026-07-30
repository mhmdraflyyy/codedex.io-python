class Pokemon:
  def __init__(self, nomor, nama, tipe, deskripsi,status):
    self.nomor = nomor
    self.nama = nama
    self.tipe = tipe
    self.deskripsi = deskripsi
    self.status = status

  def speak(self):
    print(self.nama, self.nama)

  def display_details(self):
    print(f"nomor : {self.nomor}")
    print(f"nama : {self.nama}")
    print(f"tipe : {self.tipe}")
    print(f"deskripsi : {self.deskripsi}")

    if self.status == True:
      print(f"{self.nama} sudah tertangkap!")
    else :
      print(f"{self.nama} belum tertangkap!")

pikachu = Pokemon(25, "Pikachu", ["Electric"], "Memiliki kantung listrik di pipinya.", True)
charmander = Pokemon(4, "Charmander", ["Fire"], "Ada api yang menyala di ujung ekornya.", False)
bulbasaur = Pokemon(1, "Bulbasaur", ["Grass", "Poison"], "Terdapat benih tumbuhan di punggungnya.", True)

# Uji coba untuk Pikachu
print("--- DATA POKEMON 1 ---")
pikachu.speak()
pikachu.display_details()

print("\n--- DATA POKEMON 2 ---")
# Uji coba untuk Charmander
charmander.speak()
charmander.display_details()

print("\n--- DATA POKEMON 3 ---")
# Uji coba untuk Bulbasaur
bulbasaur.speak()
bulbasaur.display_details()
