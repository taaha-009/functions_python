name = input("Your name: ")
greeting = input("The greeting of your choice: ") #good morning/afternoon/night any greeting in general

def greetings(name,msg): 
    result = f"Hello {msg}, I am {name}"
    return result

intro = greetings(name,greeting)
print(intro)


def add(a, b):
    return a + b #add 2 numbers with set values
result = add(19, 21)
print(result)

#Global variables/local variables

x = 19
def new_function():
    y = 21
    print(x + y)

new_function()

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return(x * y)

def divide(x, y):
    return(x / y)

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print(f"Sum : {add(num1, num2)}")
print(f"Difference : {subtract(num1, num2)}")
print(f"Product : {multiply(num1, num2)}")
print(f"Quotient : {divide(num1, num2)}")

def greet(name="Guest"):
    print(f"Hello, {name}")

greet()
greet("Ash")

def personinfo(name, age):
    print(f"{name} is {age} years old")

personinfo(age=25, name="Florence")

def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n - 1)
print(factorial(134))

