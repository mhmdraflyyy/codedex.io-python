tinggi = int(input("masukkan tinggi: "))
kredit = int(input("masukkan kredit: "))
if tinggi >= 137 and kredit >= 10:
  print("selamat menikmati perjalanannya!")
elif kredit >= 10 and tinggi < 137 :
  print("Anda tidak cukup tinggi untuk naik.")
elif tinggi >= 137 and kredit < 10 :
  print("Anda tidak memiliki cukup kredit")
elif tinggi < 137 and kredit < 10 :
  print("anda belum memenuhi peraturan")
else:
  print("pilihan tdk valid")