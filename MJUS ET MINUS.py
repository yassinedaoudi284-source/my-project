ch=""
while len(ch)==0 and len(ch)%2==0:
    ch=input("entrer chaine non vide :   ")
print(len(ch))
n=0
for x in ch:
    if "A"<=x<="Z":
        n+=1
print("il ya ",n," lettre majuscule")
if n>(len(ch)//2):
    print("majorite majuscule")
else:
    print("minorite majuscule")
