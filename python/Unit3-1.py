'''x = int(input())
match x:
    case 5:
        print("You entered five.")
    case x if x>10:
        print(f"Value {x} is greater than 10.")'''
x = int(input())
y = int(input())
match (x,y):
    case (5,6):
        print(f"Value {x} and {y} is (5,6)")
    case _:
        print(f"Value {x} and {y} is not (5,6)")