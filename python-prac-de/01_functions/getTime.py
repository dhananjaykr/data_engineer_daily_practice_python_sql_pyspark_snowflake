import time

def myFunc():
    start_time = time.time()
    s=0
    for dhan in range (1, n+1):
        s= s+dhan
    end_time = time.time()
    return s, start_time-end_time
n=2

print(myFunc())