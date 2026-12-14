import random
player=0
goalkeeper=0
gools=0
places=["left","right","straigt"]
print("hello")

for x in range(1,6):
    ch_goalkeeper=random.choice(places)
    print(places)
   

    choose=input(f"enter your choise")
    if not choose.isdigit() or not  3>=int(choose)>=1 :
       print("number not text")
       continue
    
    choose=int(choose)
    choose-=1
    if places[int(choose)] in ch_goalkeeper:
        print("oh false")
    else :
        gools+=1
        print("right")

print(f"your score {gools}")
if gools>=3 :
    print("you win")
else :
    print("you lose")
        
    