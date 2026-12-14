 
sentexv=input("choose(+ or - or * or /")
dd=float(input("only number "))

mpi=""


while mpi!="=" :
      yournum=float(input(" next num"))
      if sentexv=="+" :
         dd+=yournum
      elif sentexv=="-" :
          dd-=yournum
      elif sentexv=="*":
          dd*=yournum
      elif sentexv=="/" and yournum!=0:
           
          dd/=yournum
      
      
    
      else :
         print("0 no")
         break
          
      
      
      
      mp=input("enter = or enter")      
      mpi=mp
      if mp!="=":
         sentexv=str(input("choose(+ or - or * or /)"))

if sentexv in ["+","-","*","/"]:
   print(f"you result{dd}")
else :
    print("sorry,again")

