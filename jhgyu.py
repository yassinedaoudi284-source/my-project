a=int(input("saisir un entier A"))
b=int(input("saisir un entier b"))
somme=0

if b>a:
  for n in range(a,b+1):
      if n%2==0:
          somme=n+somme
print("somme")