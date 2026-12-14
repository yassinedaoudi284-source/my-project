a=float(input("entrer la cote a:"))
b=float(input("entrer la cote b:"))
c=float(input("entrer la cote c:"))
if a==b and a==c and b==c :
    print("triangle equilateral")
elif a==b and c!=a :
    print("triangle isocele")
elif a!=b and a<b<c and a!=c and a+b>c:
    print("triangle scalene")
elif a<0 or b<0 or c<0 :
    print("les longueurs doivent etre positives")
elif (a+b)<c :
    print("ce n est pas un triangle")


