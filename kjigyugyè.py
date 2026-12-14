money_shop=[]
ss=0
cc=0
ee=0
xx=0
for x in range(1,6):
    ww=int(input(f"enter your day money shop{x}"))
    money_shop.append(ww)
    ss+=ww
    xx=ww
    if ww>cc:
        cc=ww
    if x==1 :
        ee=ss
    if xx<ee :
        ee=xx
    
        
nomal_shop=ss/5
print(f"your money shop,is {money_shop}")
print(f"some of money shop is{ss}")
print(f"big money shop number{cc}")
print(f"normal money shop is {nomal_shop}")
print(f"small money  is {ee}")
days=0
days2=0
for x in money_shop :
    if x>100 :
        days+=1
    else :
        days2+=1
if days>=1 :
    print(f"please don t  buy much you buy at day much {days}")
if days2>1 :
    print(f"very good you buy good {days2}")



