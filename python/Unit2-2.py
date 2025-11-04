'''num = int(input("num: "))
if num % 3 == 0:
    print("divisible by 3")
print("thankyou")'''


year = int(input("year: "))
if (year % 4==0 and year % 100 != 0 )  or (year%400==0 and year%100==0) :
    print("leap year")
else:
    print("not leap year")