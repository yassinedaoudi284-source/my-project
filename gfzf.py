import string
word=string.ascii_lowercase+ string.ascii_uppercase
person=input("enter please")
shif=int(input("enter password of shift"))
veriable=" "

for letter in person:
    if letter==" " :
        veriable+=letter
        continue
    tyry=word.index(letter)
    
    

    
    
                
    
    if tyry==25:
        tyry=-1
    elif tyry==24:
        tyry=-2
    if tyry==51 :
        tyry=24
    elif tyry==50 :
        tyry=25
        
    dd=tyry-shif
    
    veriable+=word[dd]
    
    
print(veriable)

