descion=""
while descion!="no":

      kk=[")","}","]"]
      hh=["(","{","["]
      print(kk)
      hj=input("1")
      print(hh)
      df=input("2")
      if hj in kk and df in hh:
      
         num1=kk.index(hj)
         num2=hh.index(df)
      else :
         print("false")
         continue
      
      
      if num1==num2:
         print(hh[num2],kk[num1])
      else :
         print("false ,you have choose () {}")
         continue
      descion=input("do you continue yes or no").lower()
    
