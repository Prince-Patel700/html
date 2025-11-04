'''a = int(input("Enter any number: "))
match a:
    case 1:
        print("Number is 1")
    case 2:
        print("Number is 2")
    case _:
        print("Its is some other number")'''
age = int(input("enter a number: "))

match age:
    case 18:
        print("eligible for voting")
    case age if age > 18:
        print("eligible for voting")
    case _:
        print("not eigible for voting")
        