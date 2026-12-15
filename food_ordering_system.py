menu = {
    "paneer paratha": (120, 15, 10),
    "aloo paratha": (80, 10, 8),
    "gobi paratha": (100, 12, 9),
    "burger": (150, 20, 5),
    "pizza": (250, 30, 4)
}

#Get Custumer Name

name = " ".join(input("Please Enter Your First and Last Name: ").lower().split())                           
if name.replace(" ", "").isalpha() == False:
    print("Please Enter Valid Input")
    exit()

#validate first & last Name

if name.find(" ") == -1:
    print("Please Enter Last Name Also:")
    exit()

#Get & Validate  Custumer mobile number
m_number = input("Please Enter Your Mobile Number: ").strip()                                               
if m_number.isdigit() == False:
    print("Please Enter Valid Mobile Number")
    exit()

elif len(m_number) > 10:
    print("Mobile Number Must Not Exceed  10 Digits")
    exit()

elif len(m_number) < 10:
    print("Mobile Number Must Contain At Least  10 Digits")
    exit()

#Define Membership & Get Custumer Membership 

memership_value = {"silver","gold","platinum"}                                                 

membership = input("Please Enter Your Membership: ").strip().lower()

#Get and validate first food item
food_name1 = " ".join(input("Please Enter First Food Item Name: ").lower().split())                                      
if food_name1.replace(" ","").isalpha() == False:                                                                    
    print("Please Enter Valid Food Item Name")
    exit()

#validate food  from dictionary
elif food_name1 not in menu:
    print("Food Not Available")
    exit()

#Retrive Menu Details For the Selected Food Item
Price1,Preparation_Time1,Available_Stock1 = menu[food_name1]                                       

#asking first quantity from user and validating of digits
quantities1 = input(f"Please Enter Quantities Of {food_name1}:").strip()
if quantities1.isdigit() == False :
    print("Only Digits Are Allowed")
    exit()

#convert quantity to integer
quantities1= int(quantities1)

#validate The quatities are Greater then Zero
if quantities1 <= 0:
    print("Quantity Should be Greater than 0")
    exit()

#validating quantity value under Available stock 
elif quantities1 > Available_Stock1:
    print("Please Enter From Valid Quantity Value")
    exit()

#Get second food name and validate from menu
food_name2= " ".join(input("Please Enter Second Food Item Name: ").lower().split())
if food_name2.replace(" ","").isalpha() == False:                                                                    
    print("Please Enter Valid Food Item Name")
    exit()

elif food_name2 not in menu:
    print("Food Not Available")
    exit()

elif food_name2 == food_name1:                                                                             
    print("Sorry: Duplicate Value Not Allowed.")
    exit()

#Retrive Menu Details for the Selected Food Item
Price2,Preparation_Time2,Available_Stock2 = menu[food_name2] 

#Get Second quantity value and validate
quantities2= input(f"Please Enter Quantities Of {food_name2}:").strip()
if quantities2.isdigit() == False:
    print("Please Enter Valid Quantities Value")
    exit()

#convert quantities to integer
quantities2 = int(quantities2)
if quantities2 <= 0:
    print("Quantity Should be Greater than 0")
    exit()

#validating quantity value under Available stock 
elif quantities2 > Available_Stock2:
    print("Please Enter From Valid Quantity Value")
    exit()

#asking custumer for third food item and validating of valid name and availabilty in menu 
food_name3= " ".join(input("Please Enter Third Food Item Name: ").lower().split())
if food_name3.replace(" ","").isalpha() == False:                                                                   
    print("Please Enter Valid Food Item Name")
    exit()

elif food_name3 not in menu:
    print("Food Not Available")
    exit()

#validate of duplicate value
elif food_name3 == food_name2 or food_name3 == food_name1:                              
    print("Sorry: Duplicate Value Not Allowed.")
    exit()

#unpacking menu keys and their value
Price3,Preparation_Time3,Available_Stock3 = menu[food_name3]

quantities3= input(f"Please Enter Quantities Of {food_name3}: ").strip()
if quantities3.isdigit() == False:
    print("Please Enter Valid Quantities Value")
    exit()

#converte quantities to integer
quantities3= int(quantities3)

#validate that quatities Are Greter then Zero
if quantities3 <= 0:
    print("Quantity Should be Greater than 0")
    exit()

#validate quantity Against   Available stock 
if quantities3 > Available_Stock3:
    print("Please Enter From Valid Quantity Value")
    exit()

#Calculate Discount Based on Membership Tier
if membership == "silver":
    Discount = .05

elif membership == "gold":
    Discount = .1

elif membership == "platinum":
    Discount = .15

if membership not in memership_value:
    Discount = 0

#Determine Maximum Food Preparation time

total_preparation_time = max(menu[food_name1][1],menu[food_name2][1],menu[food_name3][1])
    
#calculate individual  item price

item_price1 =menu[food_name1][0]*quantities1
item_price2 =menu[food_name2][0]*quantities2
item_price3 =menu[food_name3][0]*quantities3
subtotal = item_price1+item_price2+item_price3

#create shopping cart Summery
shopping_cart = (f'"{food_name1}":{quantities1},"{food_name2}":{quantities2},"{food_name3}":{quantities3}')

#Display costumer Bill

print("Custumer Name:", name)
print("Ordered Food:", [shopping_cart])
print(f"Quantity Of {food_name1}, {food_name2} & {food_name3}:",quantities1+quantities2+quantities3)
print(f"Price of {food_name1}: ",item_price1)
print(f"Price of {food_name2}: ",item_price2)                    
print(f"Price of {food_name3}: ",item_price3)
print("Subtotal Price: " , item_price1+item_price2+item_price3)
print(f"Membership Discount:{round(Discount*100)}%")
print(f"Final Amount: {(subtotal-subtotal*Discount):.2f}")
print(f"Estimated Preparation Time: {total_preparation_time} mins")

#updating Available Stock After Order

menu[food_name1] = (menu[food_name1][0],menu[food_name1][1],menu[food_name1][2]-quantities1)
menu[food_name2] = (menu[food_name2][0],menu[food_name2][1],menu[food_name2][2]-quantities2)
menu[food_name3] = (menu[food_name3][0],menu[food_name3][1],menu[food_name3][2]-quantities3)

print(menu)
