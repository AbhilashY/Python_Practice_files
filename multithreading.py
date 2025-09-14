#multithreading = Used to perform multiple tasks concurrently (Multitasking)
#                   Good for I/O bound tasks like reading files or fetching data from APIS
#                   threading. Thread(target=my_function)

import threading
import time

# the below three functions working on same thread
def walk_dog(first, last):
    time.sleep(8)  # we need to wait for 8 seconds for this function to complete
    print(f"You finish walking with {first} {last} dog")

def take_out_trash():
    time.sleep(2)
    print("You take out the trash")

def  get_mail():
    time.sleep(4)
    print("You get the mail")
# we can work all at same time
# walk_dog()
# take_out_trash()
# get_mail()

chore1 = threading.Thread(target=walk_dog, args=("Sccoby","Bob"))
chore1.start()

chore2 = threading.Thread(target=take_out_trash)
chore2.start()

chore3 = threading.Thread(target=get_mail)
chore3.start()

chore1.join() # these will make sure to complete the tasks in an order.
chore2.join()
chore3.join()

print("All chores are complete")