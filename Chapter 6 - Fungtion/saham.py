stock_prices = [34.68, 36.09, 34.94, 33.97, 34.68, 35.82, 43.41, 44.29, 44.65, 53.56, 49.85, 48.71, 48.71, 49.94, 48.53, 47.03, 46.59, 48.62, 44.21, 47.21]

def price_at(x):
    return stock_prices[x - 1]

def max_price(a, b):
    return max([price_at(i) for i in range(a, b + 1)])

def min_price(a, b):
    return min([price_at(i) for i in range(a, b + 1)])

# Coba panggil fungsi buat test
print("Harga hari 5:", price_at(5))
print("Harga maksimum dari hari 1 sampai 10:", max_price(1, 10))
print("Harga minimum dari hari 1 sampai 10:", min_price(1, 10))