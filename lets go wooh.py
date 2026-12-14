import random
true_num=random.randint(0,30)
again=0
while again!=6 :
    num=int(input("enter your choice"))
    if num==true_num:
        again=6
        print("you win")
    elif num<true_num:
        print("up")
        again+=1
        print("your choice",6-again)
        
    else :
        again+=1
        print("down")
        print("your choice",6-again)
print("soory,your choice 0")