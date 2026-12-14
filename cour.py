total_millimes=int(input("saisir un montant total en millimes "))
nombre_de_dinars=total_millimes//1000
reste_en_millimes=(total_millimes%1000)

print("le montant contient",nombre_de_dinars,"dinars et ",reste_en_millimes,"millimes")