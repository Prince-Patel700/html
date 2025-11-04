'''a = [int(x) for x in input().split()]
print(a)
sum = 0
for i in range(len(a)):
    sum = sum + a[i]
print(sum)

count = 0
for i in a:
    count = count + 1
print(count)'''

'''for i in range(4):
    for j in range(4):
        print(f"loop of i {i}, loop of j {j}")'''

'''for i in range(5):
    for j in range(i):
        print(j,end=" ")
    print()'''

n= int(input())
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1,i+1):
        print(j,end=" ")
    print()