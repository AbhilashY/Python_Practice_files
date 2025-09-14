# # write a program to calculate the compound interest. Formula is A = p * pow((1 + r/n), t)
# # A = Final Amount
# # p = initial principle balance
# # r = interest rate
# # t = number of time periods elapsed
# # n = 100
#
# p = 0
# r = 0
# t = 0
#
# while p <= 0:
#     p = float(input("enter the principle:"))
#     if p <= 0:
#         print(f"principle can't be less than zero enter a valid one")
#
# while r <= 0:
#     r = float(input("enter the rate:"))
#     if r <= 0:
#         print(f"Rate can't be less than zero enter a valid one")
#
# while t <= 0:
#     t = int(input("enter the Time:"))
#     if t <= 0:
#         print(f"Time can't be less than zero enter a valid one")
#
#
# print(p)
# print(r)
# print(t)
#
# total = p * pow((1 + r/100), t)
# print(f"total is ${total:.2f}")
#
p = 0
r = 0
t = 0

while True:
    p = float(input("enter the principle:"))
    if p < 0:
        print(f"principle can't be less than zero enter a valid one")
    else:
        break

while True:
    r = float(input("enter the rate:"))
    if r < 0:
        print(f"Rate can't be less than zero enter a valid one")
    else:
        break
while True:
    t = int(input("enter the Time:"))
    if t < 0:
        print(f"Time can't be less than zero enter a valid one")
    else:
        break

print(p)
print(r)
print(t)

total = p * pow((1 + r/100), t)
print(f"total is ${total:.2f}")