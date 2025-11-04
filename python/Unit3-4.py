def fun1(name='Panda',age=12):
    """Body of the function """
    print(name, "is" ,age, "year old")
name = input()
age = int(input())
fun1(name, age)
# call the fxn by passing age as 16 and user given name.
fun1(name, age=16)
#call the fxn by only passing age and Name is defalut.
fun1(age=age)
#call the fxn by only passing age and Name is defalut.
fun1(name=name)

fun1(name=age)
#fun1(name="prince",age)   showing error
fun1(name="PP",age=age)