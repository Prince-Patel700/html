'''num = int(input())
i = 0
sum = 0
while i <= num:
    if i % 2 == 0:
        sum = sum + i 
        print(sum)
    i = i + 1'''
def calculate(a,b):
    sum = a + b
    multiplication = a*b
    divide = a / b
    sub = a - b
    return sum , multiplication , divide , sub
print(calculate(1,2))
