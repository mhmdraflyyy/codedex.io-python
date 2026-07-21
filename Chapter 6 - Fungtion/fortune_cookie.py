import random

def fortune():
  ramalan = random.randint(1, 8)
  if ramalan == 1:
    print("Don't pursue happiness – create it.")
  elif ramalan == 2:
    print("All things are difficult before they are easy.")
  elif ramalan == 3:
    print("The early bird gets the worm, but the second mouse gets the cheese.")
  elif ramalan == 4:
    print("Someone in your life needs a letter from you.")
  elif ramalan == 5:
    print("Don't just think. Act!")
  elif ramalan == 6:
    print("Your heart will skip a beat.")
  elif ramalan == 7:
    print("The fortune you search for is in another cookie.")
  elif ramalan == 8:
    print("Help! I'm being held prisoner in a Chinese bakery!")

fortune()
fortune()
fortune()


