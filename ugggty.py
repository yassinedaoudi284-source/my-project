numbers=[4,2,8,4,1,2,8,8,9]
notrange=[]
bb=0
for x in numbers:
    if x not in notrange:
        notrange.append(x)
    if x>bb and x!=9  :
        bb=x
print(bb)
    
        
print(numbers)
print(notrange)
    