#ROOTS OF QUADRACTIC EQUATION: d=(b*b)-(4ac):

a=float(input("enter a:"))
b=float(input("enter b:"))
c=float(input("enetr c:"))

d=(b*b)-(4*a*c)
print(f"d:{d}")

if d==0:
    print("roots are real and equal.")
    root1=-b/2*a*c
    root2=-b/2*a*c

elif d>0:
    print("roots are real and different.")
    root1=-b+(d)**1/2
    root2=-b-(d)**1/2
else:
    print("roots are imaginary.")
    root1=-b+(-d)**1/2
    root2=-b-(-d)**1/2
