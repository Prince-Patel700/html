day = input()
weekdays = ["Monday","Tuesday","Wednesday","Thursday","Friday"]
weekends = ["Saturday","Sunday"]
match day:
    case day if day in weekdays:
        print("Its a weekday")
    case day if day in weekends:
        print("Its a weekends")
    case _:
        print("enter a valid day")
        