# Manual example 5: simple port scanner (FIXED: timeout added so it does not take 15 minutes)
from socket import *
import time

startTime = time.time()

if __name__ == '__main__':
    target = input("Enter the hostname to be scanned: ")
    target_ip = gethostbyname(target)
    print("Starting scan on host: ", target_ip)

    for i in range(50, 500):
        s = socket(AF_INET, SOCK_STREAM)
        s.settimeout(0.5)                 # <-- added: give up on a closed port after 0.5 s
        conn = s.connect_ex((target_ip, i))   # 0 means connection succeeded = port OPEN
        if conn == 0:
            print("Port %d: OPEN" % (i,))
        s.close()

print("Time Taken in Seconds: ", time.time() - startTime)
print("Time in Minutes: ", (time.time() - startTime) / 60)
