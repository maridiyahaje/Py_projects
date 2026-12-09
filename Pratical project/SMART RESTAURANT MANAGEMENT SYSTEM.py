print("================================")
print("WELCOME TO MAQD RESTAURANT")
print("================================")

customer_name = input("Enter your name: ")
customer_id = input("Enter your id number: ")


customer = {"name": customer_name, "id": customer_id}
print("Please scan your ID card.")
print(f"Welcome, {customer_name}!\nYour ID has been verified.")

# Class choosing
while True:
    choice = int(input("Enter 1 for normal or 2 for VIP: "))
    if choice == 1:
        print("normal")
        break
    elif choice == 2:
        print("vip")
        break
    else:
        print("Invalid choice.\nPlease choose Normal or VIP.")



if choice == 1:
    print("Welcome to Normal Class\nPlease follow me to your table.")
    while True:
        people_eating = int(input("How many people are eating? "))
        if people_eating < 1 or people_eating >= 7:
            print("Invalid number.\nA table can have between 1 and 6 people.")
            continue
        else:
            break

if choice == 2:
    print("Welcome to the VIP section.")
    while True:
        people_seating = int(input("How many seats do you need? "))
        if people_seating < 2 or people_seating > 6:
            print("Invalid number.")
            continue
        else:
            break

menu = {
    "Rice": 2500,
    "Chicken": 4000,
    "Drink": 1000,
    "Dessert": 1500,
    "Fish": 3500,
    "Salad": 2000,
}

for k,v in menu.items():
    print(f"{k:<10}    |    ₦{v}")


while True:
    item_ordering = input("What would you like to order? ")
    if item_ordering in menu:
        quantity_of_items = int(input("Enter how many items: "))
        print(f"You ordered {quantity_of_items} {item_ordering}.")
        total_price = menu[item_ordering] * quantity_of_items
        print(f"Total cost: ₦{total_price:,}")
    else:
        print(f"Sorry, {item_ordering} is not available.")
        print(f"Please choose an item from the menu.")

    cart = {
    "Chicken": 0,
    "Rice": 0,
    "Drink": 0,
    "Dessert": 0,  
    "Fish": 0,
    "Salad": 0,
    } 
    while True:
        customer_order = input("What would you like to order? ")
        customer_wants_to_order_more = input("Would you like to order another item? (yes/no) ") 
        if customer_wants_to_order_more == "yes":
            print("yes")
        else:
            print("no")
        break
    

            
        



        
