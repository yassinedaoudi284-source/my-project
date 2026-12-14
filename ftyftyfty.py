tt=0
while tt!=5 :
     dd=list(map(int,input("enter 5 diffrent (moyen) to calcul your final (moyen)").split()))
     
     tt=len(dd)
     if tt==5:
        print("your moyen")
     else :
        print(f"5 moyen not {len(dd)}")
    
gg=0
mm=0
ll=0



for x in dd :
    if gg==0:
        gg=x
    else :
        
        mm=x+gg
        ll+=mm
        gg=0
    if len(dd)==5 :
        gg=0
        mm=x+gg
        ll+=mm

moyen=ll/5
if moyen>=10 :
   print("succes")
else :
   print("soory,looser")
print(ll)

