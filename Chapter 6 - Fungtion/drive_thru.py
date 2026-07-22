def get_item(argumen):
  if argumen == 1:
    print('🍔 Cheeseburger')
  elif argumen == 2:
    print('🍟 Fries')
  elif argumen == 3:
    print('🥤 Soda')
  elif argumen == 4:
    print('🍦 Ice Cream')
  elif argumen == 5:
    print('🍪 Cookie')

def welcome():
  print('''
🍔 Cheeseburger
🍟 Fries
🥤 Soda
🍦 Ice Cream
🍪 Cookie''')

welcome()

option = int(input("What would you like to order? "))
print(get_item(option))