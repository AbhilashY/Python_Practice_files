#execption = An event that interrupts the flow of a program
#           (ZeroDivisionError, TypeError, ValueError)
#           1.try, 2.except, 3.finally
#It will interrupt our program if we don't handle it gracefully
# 1 /0 #ZeroDivisionError
# 1 + "1" #TypeError

# int("pizza") #ValueError

# try:
#     #Try some code
# except Exception:
#     # Handle an exception
# finally:
#     # Do some clean up

try:
    number = int(input("Enter a number: ")) #For example we have a file opened we can close that in finally block
    print(1/number)
except ZeroDivisionError:
    print("You can't divide by zero")
except ValueError:
    print("Enter only numbers please!")
except Exception:
    print("Somthing went wrong") #It's a bad practice so we need to specify exact error that helps
finally:
    print("Do some cleanup")

