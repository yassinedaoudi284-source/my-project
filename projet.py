scores=[ ("ali",12),("sami",18),("ali",18),("sami",11),("amna",12)]
AliGAMES=0
samiGAMES=0
scoreali=0

for name,score in scores  :
    
        
    if "ali"==name :
           
           
           
        AliGAMES+=1
        if scoreali>0 and score>scoreali  :
           scoreali=score-scoreali
        elif scoreali>0 and scoreali>score :
            scoreali=scoreali-score
        elif scoreali==0 :
            scoreali=score
        elif scoreali==score :
            scoreali=0
          
              
              
    
        

print(scoreali)
