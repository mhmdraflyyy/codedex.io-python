Gryffindor = 0
Ravenclaw = 0
Hufflepuff = 0
Slytherin = 0

Q1 = int(input('''Q1) Do you like Dawn or Dusk?
1) Dawn
2) Dusk
unswer: '''))
if Q1 == 1 :
  Gryffindor += 1
  Ravenclaw += 1
elif Q1 == 2 :
  Hufflepuff += 1
  Slytherin += 1
else:
  print("input salah")

Q2 = int(input('''Q2) When I’m dead, I want people to remember me as:
1) The Good
2) The Great
3) The Wise
4) The Bold
unswer: '''))
if Q2 == 1:
  Hufflepuff += 2
elif Q2 == 2:
  Slytherin += 2
elif Q2 == 3:
  Ravenclaw += 2
elif Q2 == 4:
  Gryffindor += 2
else:
  print("input salah")

Q3 = int(input('''Q3) Which kind of instrument most pleases your ear?
1) The violin
2) The trumpet
3) The piano
4) The drum
unswer: '''))
if Q3 == 1:
  Slytherin += 4
elif Q3 == 2:
  Hufflepuff += 4
elif Q3 == 3:
  Ravenclaw += 4
elif Q3 == 4:
  Gryffindor += 4
else:
  print("input salah")

print(f"🦁 Gryffindor: {Gryffindor}")
print(f"🦅 Ravenclaw: {Ravenclaw}")
print(f"🦡 Hufflepuff: {Hufflepuff}")
print(f"🐍 Slytherin: {Slytherin}")

