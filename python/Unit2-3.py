'''marks = int(input("Enter your marks: "))
if marks > 90:
    print("A Grade")
elif 80 <= marks < 90 :
    print("B Grade")
elif 70 <= marks < 80 :
    print("C Grade")
elif 60 <= marks < 70 :
    print("D Grade")
else:
    print("Fail")'''
day = input()
weekdays = ["Monday","Tuesday","Wednesday","Thursday","Friday"]
weekends = ["Saturday","Sunday"]
if day in weekdays :
    print("Its a Weekday")
elif day in weekends:
    print("Its a weekend")
else:
    print("Enter a Valid day")

