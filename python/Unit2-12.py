'''for i in range(1,5,2):
    print(i)'''

'''for i in range(12):
    print(f"5X{i}={5*i}")'''

ls = [int(x) for x in input().split()]
print(ls)
sum1 = 0
for i in range(len(ls)):
    sum1 = sum1 + ls[i]
    print(sum1)
