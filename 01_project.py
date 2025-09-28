# Menu of PYTHON Restaurant

menu = {
    "Pizza":  60,
    "Burger": 50,
    "Pasta":  40,
    "Coffee": 80
}

# Greet
print()
print("\U0001F339 \U0001F339 \U0001F339  Welcome to my PYTHON Restaurant \U0001F339 \U0001F339 \U0001F339\n")
print("Menu of my Restaurant")
print("\U0001F355  Pizza:  60 Rs.\n\U0001F35D  Pasta:  40 Rs.\n\U0001F354  Burger: 50 Rs.\n\u2615  Coffee: 80 Rs.\n")

order_total = 0

item_1 = input("\U0000270D   Enter the name of your item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1} has been added to your order, injoi \U0001F38A \U0001F38A \U0001F38A \n") 
    print("I am definately coming soon \U0001F680 \U0001F680 \U0001F680 taking your order\n")
else:
    print(f"Sorry, \U0001F64F  \U0001F64F  \U0001F64F, your order item {item_1} is not available in my Restaurant\n")


another_order = input("Do you want to order any other item? (Yes/No)")

if another_order == "Yes":
    item_2 = input("\U0000270D   Enter The name of your second order item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"your second item {item_2} has been also added, Congratulations \U0001F38A \U0001F38A \U0001F38A\n")
    else:
        print(f"Sorry, \U0001F64F \U0001F64F \U0001F64F, your ordered item {item_2} is not available in my Restaurant\n")

print(f"The total amount of your order is {order_total} Rs. \U0001F4B5 \U0001F4B5")
print()