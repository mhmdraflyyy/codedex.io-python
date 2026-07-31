import random
nyawa = 3
angka_rahasia = random.randint(1,10)
while True:
    player = int(input("Masukkan angka tebakan: "))

    if player > angka_rahasia:
        print("terlalu besar")
        nyawa = nyawa - 1
        print(f"kesempatan mencoba sisa {nyawa}x")
    elif player < angka_rahasia:
        print("terlalu kecil")
        nyawa = nyawa - 1
        print(f"Kesempatan mencoba sisa {nyawa}x")
    elif player == angka_rahasia:
        print("Yeay tebakan kamu benar cuy!")
        break

    if nyawa == 0:
        print("YOU LOSE!!!")
        print(f"Angka Rahasinya adalah {angka_rahasia}, WLEEE")
        break