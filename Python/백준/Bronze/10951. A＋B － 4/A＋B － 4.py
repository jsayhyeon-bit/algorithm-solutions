import sys

while True:  
    temp = sys.stdin.readline()
    
    if temp == "":
        break
    else:
        A, B = map(int, temp.split())
        print(A+B)