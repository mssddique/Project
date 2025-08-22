#SCIENTIFIC CALCULATOR PROJECT 
#Hadiya Worked
import math

#Basic Operations
def addition(a,b):
    return a+b 
    
def subtraction(a,b):
    return a-b
    
def multiplication(a,b):
    return a*b 

def division(a,b):
    if b == 0:
#To handle divide by zero error 
        return "Error! Division by zero."
    return a/b

#Scientific Operations
def power(a,b):
    return math.pow(a,b)
    
def square_root(a):
    if a < 0:
        return"Error! Cannot take square root of negative number."
    return math.sqrt(a)
    
def factorial(a):
    if a < 0:
        return"Error! Factorial not defined for negative numbers."
    return math.factorial(int(a))
        
def logarithm(a):
    if a <= 0:
        return"Error! Logarithm not defined for zero or negative numbers."
    return math.log10(a) #Log base 10
    

#Sana WOrked
# Task: Trigonometric Function + Expression Mode + Main program (Difficult part)
def sine(a):
    return math.sin(math.radians(a))
    
def cosine(a):
    return math.cos(math.radians(a))
    
def tangent(a):
    return math.tan(math.radians(a))
    
#NEW FEATURE: Expression Mode
# Note: Using eval() only for project demo purposes to handle full expressions.
# In real-world applications, eval() is unsafe and should be avoided.

def evaluate_expression(expr) :
    try:
        return eval(expr)   #python automatically calculates multi-operator expressions
    except Exception as e:
        return f"Error: {e}"

# MAIN PROGRAM (Menu Loop)    
while True:
    print("\n====== SCIENTIFIC CALCULATOR =========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power (x^y)")
    print("6. Square Root")
    print("7. Factorial")
    print("8. Logarithm (base 10)")
    print("9. Sine (in radians)")
    print("10. Cosine (in radians)")
    print("11. Tangent (in radians)")
    print("12. Expression Mode (Type Full Equation)")
    print("0. Exit")
    print("-----------------------------------")
    
    choice = input("Enter your choice:")
    if choice == '1' :
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: " ))
        print("Result =", addition (x,y), "\n")
        
    elif choice == '2':
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print("Result =", subtraction (x,y), "\n")

#My Worked Sundus

    elif choice == '3':
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print("Result =", multiplication (x,y), "\n")

    elif choice == '4':
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print("Result =", division (x,y), "\n")

    elif choice == '5':
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
        print("Result =", power (x,y), "\n")

    elif choice == '6':
        x = float(input("Enter a number: "))
        print("Result =", square_root (x), "\n" )

    elif choice == '7':
        x = int(input("Enter a number: "))
        print("Result =", factorial (x), "\n" )

    elif choice == '8':
        x = float(input("Enter a number: "))
        print("Result =", logarithm (x), "\n" )

    elif choice == '9':
        x = float(input("Enter a number: "))
        print("Result =", sine (x), "\n" )

    elif choice == '10':
        x = float(input("Enter a number: "))
        print("Result =", cosine (x), "\n" )

    elif choice == '11':
        x = float(input("Enter a number: "))
        print("Result =", tangent (x), "\n" )

    elif choice == '12':  #Expresion Mode
        expr = input("Enter Full expression (e.g., 10 + 5 * 2 - 3 / 2): ")
        print("Result =", evaluate_expression(expr))

    elif choice == '0':
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! please try  again.")

    