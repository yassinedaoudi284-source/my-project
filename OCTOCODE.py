ques={"name":"" ,
      "id":"" ,
      "phone" :"" ,
}
while True :
    print("1 -  crate name s phone  \n 2 - change  \n 3 -delt  \n 4 - read \n 5-exit")
    cc=int(input("enter your choise"))
    if cc==1:
       phone=int(input("enter your number phone"))
       id1=int(input("his id"))
       name=input("his name ")
       ques["id"]=id1
       ques["name"]=name
       ques["phone"]=phone
       print(ques)
       
    elif cc==2 :
       phone_new=int(input("enter  your number phone"))

       id_new=int(input("his id"))
       name_new=input("his new name")
       ques["id"]=id_new
       ques["name"]=name_new
       ques["phone"]=phone_new
    elif cc==3 :
        ques["name"]=""
        ques["id"]=""
        ques["phone"]=""
        
        
    elif cc==3 :
       print(ques)
       
       
    elif cc==4 :
       print("i exit")
       break
    else :
        print("1 -   crate name s phone  \n 2 - change \n 3-read \n 4 - exit")
 
        
    