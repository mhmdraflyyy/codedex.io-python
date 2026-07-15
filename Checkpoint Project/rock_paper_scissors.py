import random

while True:
    a = int(input('''
=== BATU GUNTING KERTAS ===
1. '✊'(Batu).
2. '✋'(Kertas).
3. '✌️'(Gunting).
99. keluar game.
Masukkan pilihan: '''))

    b = random.randint(1, 3)

    if a == 1 and b == 1:
        print(
'''Kamu memilih: ✊
Musuh memilih: ✊
Wah Seri!!''')

    elif a == 1 and b == 2:
        print(
'''Kamu memilih: ✊
musuh memilih: ✋
Kamu Kalah!!''' )
    elif a == 1 and b == 3:
        print(
'''Kamu memilih: ✊
Musuh memilih: ✌️
Kamu Menang!!''')
        
    elif a == 2 and b == 1:
        print(
'''Kamu memilih: ✋
Musuh memilih: ✊
Kamu Menang!!''')
    elif a == 2 and b == 2:
        print(
'''Kamu memilih: ✋
Musuh memilih: ✋
Wah Seri!!''') 
    elif a == 2 and b == 3:
        print(
'''Kamu memilih: ✋
Musuh memilih: ✌️
Kamu Kalah!!''')   

    elif a == 3 and b == 1:
        print(
'''Kamu memilih: ✌️
Musuh memilih: ✊
Kamu Kalah!!''')
    elif a == 3 and b == 2:
        print(
'''Kamu memilih: ✌️
Musuh memilih: ✋
Kamu menang!!''')
    elif a == 3 and b == 3:
        print(
'''Kamu memilih: ✋
Musuh memilih: ✋
Wah Seri!!''')
    elif a == 99:
        print("Terimakasih Telah Berkunjung, (salam hangat developer ><)")
        break
    else:
        print("pilihan tidak valid!!")

