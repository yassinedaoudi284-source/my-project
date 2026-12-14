n=int(input("saisir un entier n"))

s="n est pas un nombre premier"
y=0
x=0
for i in range(2,11):
    if n%i==0 and i!=n:
      
      x+=1
      
      
    else:
        y+=1
        
        
if x>y:
    print("non premier")
    
else:
    print("premier")
        
        


        
        
        
        