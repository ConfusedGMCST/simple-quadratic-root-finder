import os
from cmath import sqrt

def quadFunc():
    a = float(input("Enter the (a) value: "))
    b = float(input("Enter the (b) value: "))
    c = float(input("Enter the (c) value: "))
    discrim = b**2-(4*a*c)
    roots = []
    if discrim > 0:
        roots = [-(b/2*a) + sqrt(b**2-(4*a*c))/2*a, -(b/2*a) - sqrt(b**2-(4*a*c))/2*a]
    else:
        roots = [-(b/2*a) + sqrt(b**2-(4*a*c))/2*a, -(b/2*a)]
    print("roots: " + str(roots))
    contFunc()

def contFunc():
    cont = input("Would you like to calculate another equation? (Y/N): ")
    if cont.capitalize() == "Y":
        clear = lambda: os.system('cls')
        clear()
        quadFunc()
    elif cont.capitalize() == "N":
        exit()
    else:
        print("Improper input. Please try again!")
        contFunc()  

quadFunc()