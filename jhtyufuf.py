nq=int(input("donner nombre de deux chiffres ou plus et positifs"))
if nq>9:
    s=0
    for i in str(nq):
        s=s+int(i)
    if s%2==0:
        print(nq,"est equilibre")
    else:
        print(nq,"n est pas equilibre")