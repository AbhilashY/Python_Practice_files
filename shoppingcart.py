#shopping cart program

item = input("enter the item you want to?")
price = float(input("enter the price?"))
quantity = int(input("enter the quantity"))
total=  price * quantity

print(f"you bought {quantity} X {item}  and the total is ${total} each {item} costs {price}")