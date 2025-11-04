'''import math
a = int(input())
b = int(input())
print(math.gcd(a,b))'''

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
x = int(input())
y = int(input())
print("GCD of", x, "and", y, "is:", gcd(x, y))