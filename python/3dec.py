# try:
#     a=int(input())
#     b=int(input())
#     print(a/b)
# except (ZeroDivisionError,ValueError )as e:
#     print("Num should not be zero or non-integer",e)

try:
    a=int(input())
    try:
        b=int(input())
        print(a/b)
    except(ZeroDivisionError,ValueError):
        print("Num should not be zero or non-integer")
    else:
        print(b**2)
except(ValueError):
    print("Num should not be non-integer")
else:
    print(a**2)


