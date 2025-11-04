tuple1 = (1,2,3,4)
tuple2 = (5,6,7,8)
tuple3 = tuple1 + tuple2
print(tuple3)
tuple4 = ('apple', 1, 2)
print(tuple4)
tuple5 = tuple1 + tuple4  # Single element tuple needs a comma
print(tuple5)
''' tuple1[0] = 5''' #tuple are immutable
tuple6 = list(tuple1) #convert to list
print(tuple6)
print(type(tuple6))
print(type(tuple1))
tuple6[0] = 5
print(tuple6)

tuple7 = tuple(tuple6) #convert back to tuple
print(tuple7)