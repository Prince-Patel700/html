gender = input("Enter your gender: ")
salary = int(input())

if salary<10000 and gender=="M":
    bonus = (0.05 * salary) + salary
elif salary<10000 and gender=="F":
    bonus = salary + (0.10 * salary)
if salary<=10000 and gender=="M":
    bonus = salary + (0.07 * salary)
elif salary<=10000 and gender=="F":
    bonus = salary + (0.10 * salary)
else:
    bonus = salary + (0.12 * salary)    
print("Diwali bonus:", bonus)