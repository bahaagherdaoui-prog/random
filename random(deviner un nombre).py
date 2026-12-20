import random
secret = random.randint(1,130)
for i in range(3):
  x=int(input("deviner le nombre "))
  if x==secret:
    print("bravo")
    break
  elif x<secret:
    print("tla3")
  else:
    print("hwed" )
else:
  print("yawiw")