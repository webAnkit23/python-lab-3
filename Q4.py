
import cmath
a = float(input("Enter coefficient a: "))
b = float(input("Enter coeff b: "))
c = float(input("Enter coeff c: "))

if a==0:
    print("Not a Quadratic equation: ")
else:
    d = b**2 - 4*a*c
    root1 = (-b + cmath.sqrt(d))/(2*a)
    root2 = (-b - cmath.sqrt(d))/(2*a)
    print("root1: ",root1)
    print("root2: ",root2)