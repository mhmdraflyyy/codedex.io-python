# Mulai dari 99 botol dan turun sampai 1
for i in range(99, 0, -1):
    # Pilihan kata 'bottle' untuk tunggal jika cuma 1
    bottle_word = "bottle" if i == 1 else "bottles"
    next_bottle_word = "bottle" if i - 1 == 1 else "bottles"
    
    print(f"{i} {bottle_word} of beer on the wall")
    print(f"{i} {bottle_word} of beer")
    print("Take one down, pass it around")
    print(f"{i - 1} {next_bottle_word} of beer on the wall\n")