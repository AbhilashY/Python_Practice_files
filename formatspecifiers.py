#fomat specifiers = {value:flags} format a value based on what flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center align
# :+ = use a plus sign to indicate positive value
# := = place sign to leftmost position
# :  = insert a space before positive numbers
# :, = comma separator


price1 = 300482.3947
price2 = -34002.3845000
price3 = 345879.2345

print(f"price of 1 is ${price1:=}")
print(f"price of 2 is ${price2:=}")
print(f"price of 3 is ${price3:<}")