details={'user':['Alex','Bob','Rose'] , 'pin' : ['1234','4567','8910'], 'balance' :['500','1000','600']}

def add(x,y):
  return x+y
  
def subs(j,l) :
  return j-l
  
while True:
 user_pin=input("enter the pin : ")
 if user_pin in details['pin'] :
   idx=details['pin'].index(user_pin)
   print('Welcome', details['user'][idx],"!")
   print(''' main menu: 
a. check the balance
b. deposit money
c. with draw money
d. exit''')
 else :
   print("wrong pin ! \n try again")
   continue
while True:
 choice=input('choose a option :')
 if choice=="a":
    print(details['balance'][idx])
 elif choice=="b":
    try:
     deposit_value=int(input('add the value you want to deposit :'))
    except ValueError:
     print('please enter numbers only.')
    else:  
     if deposit_value<= 0:
      print('please enter number greater than zero')
     elif deposit_value>=200000: 
      print('use deposit papers instead of using ATM machine \n thank for choosing us....\n come again' )
     else:
      print('add the cash to the drawer')  
      print('counting.....')
      print('''deposit successful
      thank you for choosing us
      come again...''')  
      new_bal=add(int(details['balance'][idx]),deposit_value)
      details['balance'][idx]=str(new_bal)
 elif choice=='c':
    try:
        withdraw_value=int(input('how much do you want to withdraw :'))
    except ValueError:
      print('please enter numbers only') 
    else:
      if withdraw_value<= 0:
             print('please enter value greater than zero')
      else:     
        if withdraw_value>int(details['balance'][idx]):
         print('insufficient balance....')
        else :
         print('Here your withdrawwl money \n thank you for choosing us \n come again....')
         current=int(details['balance'][idx])
         new_cr=subs(int(details['balance'][idx]),withdraw_value)
         details['balance'][idx]=str(new_cr)
 elif choice =='d':
   print('thank for choosing us \n have a good day  ')
   break
 else:
   print(' something went wrong \n try again...\n sorry for the inconvience that caused')  
   continue

 

   
    


   
 
  

 
