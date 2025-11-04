a = 5
print(a<<2)   #LEFT SHIFT bitwise operator ----> FORMULA = a * (2**n) where n is written after this '<<' this symbol.
            #solution---> 5*(2**2)= 20

print(a>>2)   #RIGHT SHIFT bitwise operator ----> FORMULA = a // (2**n) where n is written after this '>>' this symbol.
            #solition--> 5 //(2**2)= 1

gender = input("FOR male  enter M and for female enter F : ")
age = int(input("enter your age : "))

if gender == 'M' and age >= 65 or gender == 'F' and age >= 60:
    print("eligible for concession")
else:
    print("not eligible")