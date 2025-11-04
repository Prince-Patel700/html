'''n= int(input())
for i in range(1,n+1):
    print("  "*(n-i),end=" ") #2 spaces * by (n-i)
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''

list1 = [1,2,3,4,5,6]
sq = lambda x : x**2
even = lambda n : n%2==0
print(list(map(sq,(filter(even,list1)))))