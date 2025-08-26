from datetime import datetime
name=input("Enter your name")
#List of items
lists='''
rice    = rs 100/kg
sugar   = rs 30/kg
salt    = rs 30/kg
oil     = rs 110/lit
panner  = rs 1100/kg
magi    = rs 100/kg
boost   = rs 100/kg
colgate = rs 90/kg
'''
#Declaration
price=0
pricelist=[]
totalprice=0
finalprice=0
ilist=[]
qlist=[]
plist=[]
items={'rice':100,'sugar':30,'salt':30,'oil':110,'panner':1100,'magi':100,'boost':100,'colgate':90}
option=int(input("for list items press 1\n"))
if option==1:
    print(lists)
for i in range(len(items)):
    inp1=int(input("if you want to buy press 1 or 2 for exit"))
    if inp1==2:
        break
    elif inp1==1:
        item=input("Enter your items that should be present in items")
        quantity=int(input("Enter your quantity"))
        if item in items:
            price=quantity*(items[item])
            pricelist.append((quantity,item,price))
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            finalamount=gst+totalprice
        else:
            print("you item not available")
    else:
        print("You entered wrong number")
inp=input("can i bill the items yes or no")
if inp=='yes':
    pass
    if finalamount!=0:
        print(25*"=","RAJ_SUPER_MARKET",25*"=")
        print(28*" ","Kakinada")
        print('name:',name,30*" ","Date:",datetime.now())
        for i in range(len(pricelist)):
            print(i,8*" ",5*" ",'items',ilist[i],3*'',qlist[i],plist[i])