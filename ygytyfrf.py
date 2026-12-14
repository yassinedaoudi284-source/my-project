import random
nn=""
while nn!="yes" :
     computer=random.choice(range(1000,9999))
     if len(computer[1])==len(computer[2]) or len(computer[1])==len(computer[3]) or len(computer[1])==len(computer[4]) or len(computer[2])==len(computer[3]) or len(computer[2])==len(computer[4]) or len(computer[3])==len(computer[4]):
       continue
       hh=int(input("your num"))
       if hh!=computer :
         print("false")
       else :
         print("true")
         nn=int(input("hh"))
                                                                                                               