ex=""
while ex!="exit" :
      question=input("enter your text")
      
      questions=question.split()
      print(questions)
      numofword=len(questions)
      print(numofword)
      gg=" "
      vv=" "

      for x in questions :
         if gg==" " :
            gg=x
            continue
    
    
    
    
         elif len(x)>len(gg):
             gg=x
        
      xx=["0","1","2","3","4","5","6","7","8","9"]      

      print(gg)
      print(question[::-1])
      cc=0
      for vv in question :
          print(vv)
          if vv in xx:
             cc+=1
      if cc>0 :
         print(f"number of numbers is{cc}")
      else :
         print("there aren't numbers on your text")
      ex=input("enter exit or enter").lower()
    
    

   
       
        
      


    

    