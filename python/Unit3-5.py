def matrix(a,b):
    P = [[0,0],[0,0]]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                P[i][j] += a[i][k] * b[k][j]
    return P
a = [list(map(int, input().split())) for _ in range(2)]
b = [list(map(int, input().split())) for _ in range(2)]
c = matrix(a,b)
for row in c:
    print(row)


# Question 2 what is the built in fnx for airthmetic operators.