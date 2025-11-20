# Taking customer name as input
name=input("Enter your name:")
# Displaying list of items in store with price
List_items= '''
Rice                        ₹55/kg      
Wheat Flour                 ₹50/kg       
Dal                         ₹130/kg      
Sugar                       ₹45/kg       
Salt                        ₹25/kg       
Sunflower Oil               ₹130/litre 
Tea Powder                  ₹110/250 gm
'''
# Initializing variables
price=0
totalprice=0
finalprice=0
pricelist=[]
itemslist=[]
quantitylist=[]
Eachitem_pricelist=[]
#dictionary for accessing items
items={
"Rice":55,     
"Wheat Flour":50,      
"Dal":130,      
"Sugar":45,       
"Salt":25,       
"Sunflower Oil":130,
"Tea Powder":110  
}
# allowing user to select options for viewing list or exit
while True:
    option=int(input("Select 1 for exit or 2 for list of items: "))
    if option==2:
        print("Thank you for shopping")
        break    
    elif option==1:
        print("The list of item in store are:")
        print(List_items)
        #Handling multiple items
        while True:
            purchase_input=int(input("Enter 1 to buy items or 2 to exit:"))
            if purchase_input==2:
                print("Thank you for shopping")
                break
            elif purchase_input==1:
                # Asking user to enter items
                item = input("choose your items:").title()
                # Entering quantity of items 
                while True:
                    quantity_input=input("Enter quantity:")
                    if quantity_input.isdigit():
                        quantity=int(quantity_input)
                        break
                    else:
                        print("Enter valid quantity")
                # checking item availability
                if item in items:
                    price=quantity*items[item]
                    Eachitem_pricelist.append((item,quantity,items[item],price))
                    totalprice+=price
                    itemslist.append(item)
                    quantitylist.append(quantity)
                    pricelist.append(price)
                else:
                    print("The item you entered is not available.Sorry please select another item")
        if totalprice>0:
            tax=(totalprice*10)/100 
            finalprice=tax+totalprice
            # printing final bill 
            print(26*"=","Mega Mart",26*"=")
            print(26*"=","Rajamundry",26*"=")  
            print("Customer Name:",name,30*" ")
            print(75*"-")
            print(f"{"No.":<5}{"item":<14}{"Quantity":<10}{"Price":<10}")
            # Looping through the pricelist to show all purchased items
            for i in range(len(Eachitem_pricelist)):
                print(f"{i+1:<5}{itemslist[i]:<14}{quantitylist[i]:<10}{pricelist[i]:<10}")
            print(75*"-")
            print(50*" ","Total amount:","Rs",totalprice)
            print("Tax amout",50*" ","Rs",tax)
            print(75*"-")
            print(50*" ","Final amount:","Rs",finalprice)
            print(75*"-")
            print(20*" ","Thank you & keep shopping")
            print(75*"-")
