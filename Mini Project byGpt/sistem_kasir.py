total = 0
daftar_belanja = []
while True:
    print('''
---------------------------
======= MINI MARKET =======
---------------------------
1. Mie Instan       3500
2. Air Mineral      5000
3. Roti             12500
4. Susu             8000
5. Selesai''')
   
    pilihan = int(input("Pilihan: "))
    if pilihan == 5:
        break
    jumlah = int(input("Jumlah : "))
    sub_total = 0
    if pilihan == 1:
        harga_mie = 3500 * jumlah
        sub_total = harga_mie
        total += sub_total
        daftar_belanja.append(f"Mie Instan x{jumlah} = {sub_total}")
    elif pilihan == 2:
        harga_air = 5000 * jumlah
        sub_total = harga_air
        total += sub_total
        daftar_belanja.append(f"Air Mineral x{jumlah} = {sub_total}")
    elif pilihan == 3:
        harga_roti = 12500 * jumlah
        sub_total = harga_roti
        total += sub_total
        daftar_belanja.append(f"Roti x{jumlah} = {sub_total}")
    elif pilihan == 4:
        harga_susu = 8000 * jumlah
        sub_total = harga_susu
        total += sub_total
        daftar_belanja.append(f"Susu x{jumlah} = {sub_total}")
    else:
        print("Pilihan tidak valid")
    
    print("======= Struk Belanja =======")
    for i in daftar_belanja:
        print(i)
    print("-----------------------------")
    print("total belanja = " + str(total))
    print("-----------------------------")
