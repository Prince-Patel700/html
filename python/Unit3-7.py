'''
A library want to keep track of the how many bookeach student borrowed during a week. The librarian enter number of books borrowed by each student.
write a function that calculate the total and the avg books borrowed.'''
def library_tracker():
    total = 0
    no_student = int(input())
    for student in range(1,no_student+1):
        books = int(input())
        total += books
    avg = total / no_student
    print(avg)
    print(total)
library_tracker()

''' you are working for an cab company and they want you to make an application display fare base add on distance
if distance <=5km --- 50 Rs
above 15 km ---8 rs pr km'''

kilometer = float(input())
charges = 10*kilometer
if 1<=kilometer<=5:
    print("50 rs")
elif 5<kilometer<=15:
    print(charges)
elif kilometer>15:
    print(kilometer*8)

'''The rainfall analyzer, you are working with weather department and 
you have to analyze the rainfall data for 7 days.
Create a function that calculate the average rainfall, maximum rainfall and minimum rainfall'''

def rainfall_analyzer():
    rain = []
    values = input().split()
    for value in values:
        rain.append(float(value))
    avg = sum(rain)/ len(values)
    print(avg)
    maximum = max(rain)
    print(maximum)
    minimum = min(rain)
    print(minimum)

rainfall_analyzer()