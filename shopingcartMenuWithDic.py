#Concession stand program

menu = {"samosa": 3.00,
        "cake": 5.00,
        "biscuit": 2.00,
        "popcorn": 4.00}

cart = []
total = 0

print("-------------menu--------------")
for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")

while True:
    food = input("Select an item (q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

for food in cart:
    total = total + menu.get(food)
    print(food, end=" ")

print()
print(f"Total is: ${total:.2f}")





