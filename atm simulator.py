solde=1000
while True :
    s=int(input("entrer ton choix"))
    if s==1:
        e=float(input("argent"))
        if e>0:
           if e>solde :
              print("solde insuffisant")
           else :
              solde-=e
              print("retrait ressi")
    elif s==2 :
        ton_argent=float(input("ton argent"))
        if ton_argent>0:
          solde+=ton_argent
    elif s==3:
        print("ton solde est",solde,"DT")
    elif s==4:
        print("au revoir")
        break
    else :
        print("choix invalide")