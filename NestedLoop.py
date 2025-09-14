#Nested Loop: A loop within another loop (outer, Inner)



# for y in range(3):
#     for x in range(0,11):
#         print(x,end="")
#     print()

#user input of rows, coloum and symbol to print a rectangle
rows = int(input("enter the rows:"))
coloumn = int(input("enter the Coloumn:"))
symbol = input("enter the symbol:")

for x in range(rows):
    for y in range(coloumn):
        print(symbol,end="")
    print()
