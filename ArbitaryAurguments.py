# Arbitary Aurguments
# *args     = allows you to pass multiple non-key arguments
# **kwargs  = allows you to pass multiple keyword-arguments
#           * unpacking operator

# def add(x,y):
#     return x + y
#
# print(add(1,2,3))

# def add(*args):
#     total = 0
#     for arg in args:
#         total += arg
#     return total
#
# print(f"Total is: {add(1,2,3,4,5)}")

# def display_name(*args):
#     for arg in args:
#         print(arg, end=" ")
#
# display_name("hello", "abhi", "kolla")

# def print_address(**kwargs):
#     # print(type(kwargs))
#     for value in kwargs.values():
#         print(value)
#     for key in kwargs.keys():
#         print(key)
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
#
#
# print_address(street="429 deerpath ST",
#               apt="100",
#               city="Leander",
#               state="TX",
#               zip=78641)

def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    # for value in kwargs.values():
    #     print(value, end=" ")
    if "apt" in kwargs:
        print(f"{kwargs.get("street")} {kwargs.get("apt")}")
        print(f"{kwargs.get("pobox")}")
    elif "pobox" in kwargs:
        print(f"{kwargs.get("street")}")
        print(f"{kwargs.get("pobox")}")
    else:
        print(f"{kwargs.get("street")}")
    print(f"{kwargs.get("city")} {kwargs.get("state")}, {kwargs.get("zip")}")

shipping_label("Dr","Ram","Miryala","great",
               street="429 deerpath ST",
                # apt="100",
               # pobox = "PO box =456",
                city="Leander",
                state="TX",
                 zip=78641)