import random
pertanyaan = input("pertanyaan: ")
no_acak = random.randint(1, 9)
if no_acak == 1:
  print("Yes - definitely.")
elif no_acak == 2:
  print("It is decidedly so.")
elif no_acak == 3:
  print("Without a doubt.")
elif no_acak == 4:
  print("Reply hazy, try again.")
elif no_acak == 5:
  print("Ask again later.")
elif no_acak == 6:
  print("Better not tell you now.")
elif no_acak == 7:
  print("My sources say no.")
elif no_acak == 8:
  print("Outlook not so good.")
elif no_acak == 9:
  print("Very doubtful.")
else:
  print("number not valid")