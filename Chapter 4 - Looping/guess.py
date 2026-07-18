guess = 0
tries = 0
while guess != 6 and tries < 5:
  tries += 1
  print("percobaan ke - ", tries)
  guess = int(input('Guess the number: '))
if guess == 6:
  print('you win')
else:
  print('you lose')

print('Done')
