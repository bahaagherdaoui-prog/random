def somme(a,op,b):
  if op=="+":
      return a+b
  elif op=="-":
        return a-b
  elif op=="/":
    return a/b

x= int(input("x "))
op= (input("op "))
y= int(input("y "))
print(somme(x,op,y))