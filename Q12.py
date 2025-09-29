
Items = input("Enter the item type u want to buy: ")
price = int(input("Enter the price of item: "))
if(Items=="Daily Essentials"):
    print("The tax will reduced from :",(price*12)/100,"to",(price*5)/100)
elif(Items=="HealthCare Sector"):
     print("The tax will reduced from :",(price*18)/100,"to",(price*5)/100)
elif(Items=="Education"):
     print("The tax will reduced from :",(price*18)/100,"to",0)
elif(Items=="Automobiles"):
     print("The tax will reduced from :",(price*28)/100,"to",(price*18)/100)
elif(Items=="Electronics"):
     print("The tax will reduced from :",(price*28)/100,"to",(price*18)/100)
elif(Items=="Agriculture"):
     print("The tax will reduced from :",(price*12)/100,"to",(price*5)/100)
else:
    print("No tax will reduce ")