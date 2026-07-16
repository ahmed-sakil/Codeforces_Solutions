import math

n = int(input())
x = math.floor(n/5)

if n%5 == 0:
    print(x)
else:
    print(x+1)