stock={"samsung":5 ,
       "iphone":3 ,
       "infinix":7,
}
price={"samsung":150,
       "iphone":120,
       "infinix":80,
}
total=0
question=""
num=int(input("how much range"))

while num!=0 or question!="yes"  :
      if num==0 :
         num=int(input("how much range"))
 
          
       
               
    

       if num>0:
          for x in range(num):
              ecran=input("enter kind")
              print(x)
              
              if ecran in price and stock[ecran]>0:

               
                 total+=price[ecran]
              

                 stock[ecran]-=1
              else :
                 print(f"oh there are 0 ecran of{ecran}")
                 
                 
                 per=input("do you closet this")
                 if per=="yes":
                    break
                    print(num)
                 
              
                 print(stock[ecran])
       print(total)
              question=input("do you close this program")
              
              
                      
              

        
    