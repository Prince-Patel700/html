a = int(input())
b = int(input())
if a==0 or b==0:
    print("value must be non zero")
else:
    x = a
    y = b
    while y!=0:
        remainder = x%y
        x = y
        y = remainder
    gcd = x
    print(gcd)