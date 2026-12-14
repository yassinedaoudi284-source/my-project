num=int(input("entrer le nombre de 3 chiffres"))
e=num//100
ee=(num %100)//10
eee=(num%100)%10
num1=(eee*100)+(ee*10)+(e)
if ee==0 and eee==0:
    num1=int(str(eee)+str(ee)+str(e))
    print(num1)
    print("non palindrome")
    
elif num1==num:
    print("palindrome")
else:
    print("non palindrome")
