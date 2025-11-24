# This is a basic calculator for performing simple arithmetic operations


print("Welcome to Simple Calculator")
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")


#for addition 
def add(x, y):
    return x + y
 #for subtraction
def subtract(x, y):
    return x - y

#for multiplication
def multiply(x, y):
    return x * y

#for division
def divide(x, y):
    if y == 0:
        return "undetermined"
    return x / y
 

# select the operations
choice = input("Enter choice (1/2/3/4): ")

#select the numbers in which you want to do operations
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

#conditions
if choice == '1':
    print("Result:", add(num1, num2))
elif choice == '2':
    print("Result:", subtract(num1, num2))
elif choice == '3':
    print("Result:", multiply(num1, num2))
elif choice == '4':
    print("Result:", divide(num1, num2))
else:
    print("Invalid Input")