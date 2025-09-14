import time

my_time = int(input("enter time to countdown:"))

for x in range(my_time, 0, -1):
    sec = x % 60
    min = int(x/60) % 60
    hou = int(x/3600)
    print(f"{hou:02}:{min:02}:{sec:02}")
    time.sleep(1)
print("Times Up")