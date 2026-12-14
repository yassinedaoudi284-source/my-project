print("bienvenue sur notre cacule")
num1=float(input("entrer la premiere nombre"))
num2=float(input("entrer le dexieme nombre"))
signe=str(input("entrer le signe pour continuer le calcul"))
if signe=="+":
    print(num1+num2)
elif signe=="-":
    print(num1-num2)
elif signe=="*":
    print(num1*num2)
elif signe=="/" :
    if num2!=0:
        print(num1/num2)
    else:
        print("il ne faut pas divise par 0")
    
else :
    print("il faut entrer +,-,*,/")