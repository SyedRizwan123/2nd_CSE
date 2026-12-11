#What are Functions ?
"""1. A function is a block of code that performs a specific task
   2. it helps in reusing code and makes your program more organized
   3. we can call a function multiple times
   4. functions can take input(arguments) and can return a value
   5. A function in Python is a block of reusable code that performs a specific task.
   6. Instead of writing the same code again and again, you can put it inside a function and call it whenever needed.
"""

# Key Points:
"""
1. Reusable code block
2. take inputs (arguments)
3. Return value (optional)
4. Reduce code duplication
5. Improve code readability
6. has its own scope(local variable)
"""
#creating function
"""def function_name():
    #function body
    return"""
    
#Calling a function
"""
1. After defining a function we call it using its name 
2. Arguments are passed inside parenthese

result=function_name(10,20)
print(result)
"""
"""def my_name():
    print("Hello Vignan")
my_name()
my_name()"""

"""def add():
    print(5+10)
add()
add()"""

#Function with Arguments
"""
1. Arguments are the value we pass to a function.
2. They can be positional or Keyword arguments.
"""
"""def add(a,b):
    print(a+b)
#add(5,6)   #positional Arguments
add(b=6,a=7)"""  #Keyword Arguments

#Passing parameter to functions
"""def my_fun2(name):
    print("Hello",name)

my_fun2("Syed")
my_fun2("Alice")
my_fun2("John")
my_fun2([1,2,3])
my_fun2((1,2,3))"""

#passing the multiple parameters

"""def print_coordinate(x,y):
    print('Coordinates are (',x,',',y,')')
print_coordinate(5,8)

def addition(a,b):
    print(a+b)
    print(a-b)
addition(5,3)"""

# we can pass the parameters in any order
"""def print_coordinate(y=8, x=5):
    print('Coordinates  (',x,',',y,')')  
print_coordinate(5,8)"""


#skipping parameters
"""def print_coordinate(x,y=0):
    print('Coordinates are(',x,',',y,')')
print_coordinate(5)"""

"""def print_coordinate(x=-1,y=0):
    print('Coordinates are(',x,',',y,')')
#print_coordinate(5,6)
#print_coordinate(5)
#print_coordinate()
print_coordinate(y=5)"""

#Returning values: return statement is used to send a value back to the caller of the function.
# It allows a function to produce an output that can be used later in the program.
#Example: A function that calculates the square of a number and returns the result.

#The difference between print and return is 
# that print displays the output to the console, while return sends the value back to the caller for further use in the program.
"""def isEven(x):
    #print("checking whether number is even or not")

    if x%2==0:
        return True
    else:
        return False
    
print('2 is even:', isEven(2))
print('3 is even:', isEven(3))"""



"""def addition(a,b):
    return a+b

result = addition(2,3)
print(result)"""


#Returning multiple values:unlike several other languages python allows you to return multiple values
"""def squareandcube(x):
    return x*x, x*x*x
x2=squareandcube(3)
print('3 square is', x2)
x2,x3=squareandcube(3)         #this is packing and unpacking concepts
print('3 square is', x2)
print('3 cube is',x3)"""

def squareandcube(x):
    return x*x,x*x*x, x*x*x*x

#my_val=squareandcube(2)
#print(my_val)
#my_val,my_val1,my_val2=squareandcube(2)
#print(my_val,my_val1,my_val2)

#(x2,_,_)=squareandcube(3)   #here we can control over the unpacking of the Tuple
#print(x2)

#(_,x3,_)=squareandcube(3)
#print(x3)
"""(_,_,x4)=squareandcube(3)
print(x4)"""

#we can also achieve the same thing by returning a dict
"""def squarandcube(x):
    return{'x2':x*x, 'x3':x*x*x}
ret = squarandcube(3)

print('3 square is:',ret['x2'])
print('3 cube is :',ret['x3'])"""

#functions are objects
#here object means that we can assign a function to a variable, pass it as an argument to another function, or return it from another function.
"""def squareandcube(x):
    return x*x,x*x*x
my_fun = squareandcube       #Here my fun is Object and squareand cube is function, if we give squareandcube(3) my_fun will change as variable
x2,x3=my_fun(3)
print('3 square is:',x2)
print('3 cube is:',x3)"""

"""In Python, functions are first-class objects, 
which means you can pass a function as an argument to another function"""
"""def add(a,b):
    print(a+b)
add(10,20)"""  # Call the function with arguments 10 and 20)

"""def display():
    print("Hello Students")
def execute(func):
    func()   # Calling the function passed as parameter

execute(display)"""  # Pass the display  
"""How it works
1.	display() is a function. 
2.	execute(func) accepts a function as a parameter. 
3.	execute(display) passes the function itself (without parentheses). 
4.	Inside execute(), func() calls the passed function. 
"""

#Suppose you want to perform different operations on numbers.
"""def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def calculator(operation, x, y):
    return operation(x, y)
print(calculator(add, 10, 5))
print(calculator(multiply, 10, 5))"""

"""
Explanation
•	add and multiply functions are passed to calculator. 
•	calculator executes whichever function is received.
Where it is used in real projects?
•	Event handling (button click functions) 
•	Callbacks 
•	Decorators 
•	Sorting and filtering functions 
•	Frameworks like Django and Flask internally use this concept 
"""
#Example with sorted():
"""students = ["Rizwan", "Ali", "Ahmed"]
result = sorted(students, key=len)
print(result)"""
#Here len function is passed as a parameter to sorted().
#passing a function as an argument to another function.

"""# Define a function named 'square' that takes one argument 'x'
def square(x):
    # Return the square of x (x multiplied by itself)
    return x * x

# Define another function named 'cube' that takes one argument 'x'
def cube(x):
    # Return the cube of x (x multiplied by itself three times)
    return x * x * x

# Define a function named 'process3' which accepts another function as an argument (fun)
def process3(fun):    # here we are passing a function as a parameter
    # Inside this function, call the function 'fun' with the value 3 and print the result
    print(fun(3))

# Call 'process3' and pass the 'square' function as argument
# This means inside process3, 'fun' will point to 'square'
# So, it will execute: print(square(3)) → 9
process3(square)
# Call 'process3' again and pass the 'cube' function as argument
# This means inside process3, 'fun' will point to 'cube'
# So, it will execute: print(cube(3)) → 27
process3(cube)"""


#function inside a function (nested function).
#Simple Example
# Outer function
"""def outer():
    # Inner function
    def inner():
        print("I am Inner Function")
   
    print("I am Outer Function")
    inner()  # Call the inner function
outer()"""  # Call the outer function to execute the code

#Another Example (Returning Inner Function)
# Outer function
"""def outer():

    # Inner function
    def inner():
        print("Hello Students")

    # Return inner function
    return inner

# Store returned function
result = outer()

# Call returned function
result()"""

# Create an empty dictionary to store all users
"""users = {}

# 1. SIGN UP MODULE
def signup():
    print("\n--- SIGN UP ---")
    username = input("Enter new username: ")    #Syed123@gmail.com
    
    # Check if username already exists
    if username in users:
        print(" Username already exists! Try another one.")
    else:
        password = input("Enter new password: ")   #Syed@123
        users[username] = password  # Store username and password in dictionary
        print("Account created successfully!")

#2. LOGIN MODULE
def login():
    print("\n--- LOGIN ---")
    username = input("Enter username: ")     #Syed123@gmail.com
    password = input("Enter password: ")     #Syed@123

    # Check if username exists and password matches
    if username in users and users[username] == password:
        
        print(" Login Successful! Welcome,", username)
    else:
        print(" Invalid username or password!")
#3. MAIN MENU
def main():
    while True: # This creates an infinite loop that will keep showing the menu until the user chooses to exit.
        print("\n===== MENU =====")
        print("1. Sign Up")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            signup()
            print(users)
        elif choice == '2':
            login()
        elif choice == '3':
            print(" Goodbye!")
            break
        else:
            print(" Invalid choice, please try again.")
# Run the program
main()"""

#Without Decorator
"""def greet():
    print("Hello")
greet()"""  # Call the function to execute its code

# This is the decorator function
"""def my_decorator(func):
    # Inner function (wrapper)
    def wrapper():

        # Executes before original function
        print("Welcome")
        func()
        # Executes after original function
        print("Thank You")
    return wrapper

# Original function
def greet():
    print("Hello Students")

# Applying decorator manually
greet = my_decorator(greet)
greet()"""  # Call the decorated function to see the effect

"""Python Shortcut Syntax
Instead of:
greet = my_decorator(greet)
Python provides @."""

"""def my_decorator(func):

    def wrapper():
        print("Welcome")
        func()
        print("Thank You")

    return wrapper
@my_decorator
def greet():
    print("Hello Students")
greet()"""

"""Easy Interview Definition
Decorator: A decorator is a function that takes another function as input, adds extra functionality to it, and returns a new function without modifying the original function's code.
One-line definition
A decorator is a function that wraps another function to add extra behavior before or after its execution."""

"""def list_1(nums):
    print("Original List:", nums)

list_1([1, 2, 3, 4, 5])"""

#default function arguments and passing functions as parameters.
# Define a function named 'num' that takes one argument 'x'
"""def num(x):
    # It simply returns the same number (no change)
    return x

# Define a function named 'square' that takes one argument 'x'
def square(x):
    # Returns the square of x (x multiplied by itself)
    return x * x

# Define a function named 'cube' that takes one argument 'x'
def cube(x):
    # Returns the cube of x (x multiplied three times)
    return x * x * x

# Define a function named 'process3' that accepts another function as an argument.
# Here 'fun=num' means: by default, 'fun' will refer to the 'num' function
def process3(fun=num):
    # Call the function stored in 'fun' with value 3, and print the result.
    print(fun(3))

# Function calls start here

# Call 'process3()' with no argument.
# Since no function is passed, the default 'fun=num' will be used.
# So this executes: print(num(3)) → print(3)
process3()

# Call 'process3(num)' explicitly passing the 'num' function.
# So this executes: print(num(3)) → print(3)
process3(num)

#Call 'process3(square)' and pass the 'square' function.
# Inside process3: 'fun = square'
# So it executes: print(square(3)) → print(9)
process3(square)

#Call 'process3(cube)' and pass the 'cube' function.
# Inside process3: 'fun = cube'
# So it executes: print(cube(3)) → print(27)
process3(cube)"""

#lambda: By using lambda function, we can define this function in a single line 
"""def square(x):
    return x*x #previously we defined a function like this"""
#By using lambda
"""
print('lambda',square(3))
add = lambda a,b:a+b 
print(add(3,8))"""

# print in single line
add = lambda a,b:a+b; print(add(3,8))

"""def process3(fun):
    print(fun(3))
process3(lambda x:x*x)
process3(lambda x:x*x*x)"""

#Calculator App
# Function for addition
"""def add(a, b):
    return a + b

# Function for subtraction
def subtract(a, b):
    return a - b

# Function for multiplication
def multiply(a, b):
    return a * b

# Function for division
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error! Division by zero."

def menu():
    print("\n----- Simple Calculator -----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

#repeats the block as long as the condition is True.
#the condition is always True, meaning the loop will run forever (infinite loop) until you manually stop it with a break statement.
while True:  #to keep showing the calculator menu continuously until the user types '5' (Exit option).
    menu()
    choice = input("Enter your choice (1-5): ")

    if choice == '5':
        print("Exiting Calculator... Goodbye!")
        break

    # Get input numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Perform operation based on choice
    if choice == '1':
        print("Result:", add(num1, num2))
    elif choice == '2':
        print("Result:", subtract(num1, num2))
    elif choice == '3':
        print("Result:", multiply(num1, num2))
    elif choice == '4':
        print("Result:", divide(num1, num2))
    else:
        print("Invalid choice! Please try again.")"""


"""What is a Recursion Function?
A recursive function is a function that calls itself directly or indirectly to solve a problem. 
It repeatedly solves a smaller part of the problem until it reaches a condition called the base case, 
which stops further recursive calls
# this should be at least one if statement used to terminate the recursive function.
# it doesn't contain any looping statements."""

"""How it works:
The function calls itself repeatedly until it reaches the base case.
Each call waits for the next call to finish before returning a result."""


"""def robo():
    print('Hello')
    robo()

print(robo()) """

#controll the program 
"""def robo(count):
    #We must give it a base condition — a condition where it stops calling itself.
    if count == 0:           # base condition — stop when count becomes 0
        return
    print("Hello")
    robo(count - 1)          # recursive call, reducing count by 1

robo(5)"""


#Factorial of a number using recursion
# define a function named 'factorial' that takes one parameter 'n'
"""def factorial(n):
    # check the base case: when n == 1 we stop the recursion
    if n == 1:
        return 1             # base case: factorial(1) = 1
    else:
        # recursive case:
        # return n multiplied by the factorial of (n-1)
        # this calls the same function with a smaller argument
        return n * factorial(n-1)  #it is recursive call

# call the function with n = 5 and print the result
print('Factorial of 5 is:', factorial(5))"""


"""factorial_recursive(5)
→ 5 * factorial_recursive(4)
→ 5 * (4 * factorial_recursive(3))
→ 5 * (4 * (3 * factorial_recursive(2)))
→ 5 * (4 * (3 * (2 * factorial_recursive(1))))
→ 5 * 4 * 3 * 2 * 1 = 120
"""
"""✅ Pros:
Simple, elegant, short code.
Demonstrates mathematical definition directly (n! = n × (n−1)!).

❌ Cons:
More memory usage (each function call is stored in the call stack).
Can cause RecursionError if n is too large (Python recursion limit ≈ 1000).
Slightly slower due to repeated function calls."""


"""Fibonacci series is a sequence of numbers in which each number is obtained by adding the previous two numbers."""
#The standard Fibonacci sequence starts with: 0, 1
#Suppose I ask you to write a Python program that prints the first 10 Fibonacci numbers. How can we do it?

"""Formula: F(n)=F(n−1)+F(n−2)
   Starting values: F(0)=0,F(1)=1"""

# Prompt the user to input the number of terms they want in the Fibonacci series
"""n = int(input("Enter the number of terms: "))  #10

# Initialize the first two numbers of the Fibonacci series
first = 0
second = 1

# Print the first two numbers of the Fibonacci series
print("Fibonacci Series:", first, ",", second, end=", ")

# Loop to generate and print the remaining terms of the Fibonacci series
for i in range(2, n):    #10
    # Calculate the next term in the Fibonacci series
    next_term = first + second    #0+1=1, 1+1=2 1+2=3,2+3=5, 3+5=8, 5+8=13
    #8+13=21, 13+21=34
    # Print the next term of the Fibonacci series
    print(next_term, end=", ")
    
    # Update the values of 'first' and 'second' for the next iteration
    first = second    #1``  1,2, 3,5,8,13,21
    second = next_term  #1, 2,3,5,8,13,21,34

# Print a newline character to end the output
print()"""


"""def fibonacci(n):
    # Define a function named fibonacci().
    # It takes one argument 'n'.
    # The function returns the nth Fibonacci number.

    if n <= 1:
        # Base condition of recursion.
        # If n is 0 or 1, simply return n.
        #
        # fibonacci(0) → 0
        # fibonacci(1) → 1

        return n

    else:
        # If n is greater than 1,
        # calculate the Fibonacci number using recursion.

        return fibonacci(n - 1) + fibonacci(n - 2)
        # Call the same function two times:
        #
        # fibonacci(n - 1)
        # fibonacci(n - 2)
        #
        # Then add both results.
        #
        # Example:
        # fibonacci(5)
        # = fibonacci(4) + fibonacci(3)
        # = 3 + 2
        # = 5


# Ask the user how many Fibonacci terms they want
terms = int(input("Enter number of terms: "))

# Print a heading
print("Fibonacci Series:")

# Loop from 0 up to terms - 1
for i in range(terms):

    # Call fibonacci(i) for each value of i
    # and print the result.
    #
    # end=" " keeps all numbers on the same line.
    print(fibonacci(i), end=" ")"""

#Map Function
#What is map():map() applies a function to each element in a list (or iterable).
#Syntax:map(function, iterable)

# Initialize a list named 'numbers' with integers from 1 to 5.
"""numbers = [1, 2, 3, 4, 5]

# Use the map() function to apply a lambda function to every item in the 'numbers' list.
# The lambda function (lambda x: x ** 2) calculates the square of each element (x).
# The map() function returns a map object (an iterator).
# list() explicitly converts this map object into a list named 'squares'.
# 'squares' will contain [1, 4, 9, 16, 25].
squares = list(map(lambda x: x ** 2, numbers))

# Print the contents of the 'squares' list to the console.
# This outputs: [1, 4, 9, 16, 25]
print(squares)"""

#Example 2: Convert All Strings to Uppercase
names = ["rizwan", "imran", "shaik"]
upper_names = list(map(str.upper, names))
print(upper_names)

#Example 3: Convert Temperatures from Celsius to Fahrenheit
# Initialize a list named 'celsius' containing temperatures in degrees Celsius.
# Use: This list holds the input data for the conversion.
"""celsius = [0, 10, 20, 30, 40]

# Use the map() function to apply a conversion formula to every item in the 'celsius' list.
# The formula (lambda c: (c * 9/5) + 32) is applied to each element 'c'.
# The list() function converts the resulting map object into a list named 'fahrenheit'.
# Use: This line performs the conversion of all temperatures from Celsius to Fahrenheit efficiently.
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))

# Print the contents of the newly created 'fahrenheit' list to the console.
# The output will be the Fahrenheit equivalents: [32.0, 50.0, 68.0, 86.0, 104.0]
# Use: This displays the result of the program.
print(fahrenheit)"""

#Example 4: Using map() with a Defined Function
# Define a function named 'square' that takes one argument 'x'.
"""def square(x):
    # Return the square of x (x multiplied by itself)
    return x * x
# Initialize a list named 'numbers' with integers from 1 to 5.
numbers = [1, 2, 3, 4, 5]
# Use the map() function to apply the 'square' function to every item in the 'numbers' list.
squared_numbers = list(map(square, numbers))
# Print the contents of the 'squared_numbers' list to the console.
print(squared_numbers)"""

#What is filter()?filter() is used to select elements that meet a condition (returns True).
#Syntax:filter(function, iterable)
# Initialize a list named 'numbers' containing a mix of integers.
# Use: This list holds the input data that will be filtered.
"""numbers = [10, 15, 20, 25, 30]

# Use the filter() function to select elements from 'numbers' based on a condition.
# The lambda function (lambda x: x % 2 == 0) checks if a number (x) is even.
# (x % 2 == 0) returns True for even numbers and False for odd numbers.
# filter() returns a filter object (an iterator) containing only the numbers that satisfy the condition (True).
# list() converts this filter object into a new list named 'evens'.
# 'evens' will contain [10, 20, 30].
evens = list(filter(lambda x: x % 2 == 0, numbers))

# Print the contents of the 'evens' list to the console.
# This outputs: [10, 20, 30]
# Use: This displays the final result after the filtering operation.
print(evens)"""

#Example 2: Filter Names Starting with 'A'
"""names = ["Alice", "Bob", "Anna", "Charlie", "Amanda"]
a_names = list(filter(lambda name: name.startswith('A'), names))
print(a_names)"""

#Example 3: Filter Numbers Greater Than a Threshold
# Initialize a list named 'numbers' containing integers.
"""numbers = [5, 12, 18, 7, 3, 25, 30]
# Define a threshold value for filtering.
threshold = 10
# Use the filter() function to select numbers greater than the threshold.
greater_than_threshold = list(filter(lambda x: x > threshold, numbers))
# Print the contents of the 'greater_than_threshold' list to the console.
print(greater_than_threshold)"""

#What is reduce()?reduce() applies a function cumulatively to all elements in a list.
#Note: It’s part of the functools module.

#Syntax:
"""from functools import reduce
reduce(function, iterable)"""
# Import the 'reduce' function from the 'functools' module.
# Use: The 'reduce' function is necessary for performing cumulative operations on an iterable.
from functools import reduce

# Initialize a list named 'numbers' with integers from 1 to 5.
# Use: This is the iterable data set on which the reduction operation will be performed.
numbers = [1, 2, 3, 4, 5]

# Use the reduce() function to cumulatively apply the lambda function to the items of 'numbers'.
# The lambda function (lambda a, b: a + b) takes two arguments:
#   'a' (the accumulator/running total) and
#   'b' (the current item from the list).
# The function returns the sum (a + b), which becomes the new 'a' in the next step.
# The result of the final cumulative addition is stored in the 'total' variable.
# 'total' will contain 1 + 2 + 3 + 4 + 5, which is 15.
total = reduce(lambda a, b: a + b, numbers)

# Print the final calculated value of 'total' to the console.
# This outputs: 15
# Use: This displays the sum of all elements in the 'numbers' list.
print(total)

"""The ternary operator in Python is a concise way to write an if-else statement in a single line. 
It's often used to assign a value to a variable based on a condition."""
#Syntax and Structure:value_if_true if condition else value_if_false

#Traditional if-else:
"""score = 75
if score >= 60:
    status = "Pass"
else:
    status = "Fail"
# status is "Pass" """

#Ternary Operator:
"""score = 75
status = "Pass" if score >= 60 else "Fail"; print(status) """
# status is "Pass"

# Import the 'reduce' function from the 'functools' module.
# Use: The 'reduce' function is necessary for performing cumulative operations (like finding the max) on an iterable.
"""from functools import reduce
# Initialize a list named 'numbers' with integers.
# Use: This is the iterable data set where we want to find the largest value.
numbers = [5, 3,10, 6, 2, 8]
# Use the reduce() function to cumulatively find the maximum value in the list.
# The lambda function (lambda a, b: a if a > b else b) is applied to the items:
#   'a' is the current maximum found so far (the accumulator).
#   'b' is the current item being compared.
# It uses a ternary operator to return the larger of 'a' and 'b' to be used as the new 'a' in the next step.
# The final result, the largest number in the list, is stored in the 'maximum' variable.
# 'maximum' will contain 10.
maximum = reduce(lambda a, b: a if a > b else b, numbers)
# Print the final calculated value of 'maximum' to the console.
# This outputs: 10
# Use: This displays the largest element found in the 'numbers' list.
print(maximum)"""

"""def count_even_odd(numbers):
    even =list(filter(lambda x: x % 2 == 0, numbers))
    odd = list(filter(lambda x: x % 2 != 0, numbers))
    return len(even), len(odd)

nums = [1, 2, 3, 4, 5, 6]
even_count, odd_count = count_even_odd(nums)
print("Even:", even_count, "Odd:", odd_count)"""


#Find Sum of Squares using Map & Reduce
# Import the 'reduce' function from the 'functools' module.
# Use: The 'reduce' function is necessary for performing cumulative operations (like summation) on an iterable.
"""from functools import reduce

# Initialize a list named 'numbers' with integers from 1 to 4.
# Use: This is the starting iterable data set.
numbers = [1, 2, 3, 4]

# Use the map() function to apply a lambda function (squaring) to every item in 'numbers'.
# The lambda function (lambda x: x ** 2) calculates the square of each element (x).
# list() converts the resulting map object into a new list named 'squares'.
# 'squares' will contain [1, 4, 9, 16].
# Use: This transforms the list of numbers into a list of their squares.
squares = list(map(lambda x: x ** 2, numbers))

# Use the reduce() function to cumulatively apply the lambda function (addition) to the items of 'squares'.
# The lambda function (lambda a, b: a + b) sums the elements: 'a' is the running total, 'b' is the current item.
# The result of the cumulative addition is stored in the 'result' variable.
# 'result' will contain 1 + 4 + 9 + 16, which is 30.
# Use: This calculates the sum of all elements in the 'squares' list.
result = reduce(lambda a, b: a + b, squares)

# Print the final calculated value of 'result' to the console, preceded by a descriptive string.
# This outputs: Sum of squares: 30
# Use: This displays the final output of the program.
print("Sum of squares:", result)"""


# Initialize a list named 'words' containing several strings.
# Use: This is the input data set that will be filtered to find palindromes.
"""words = ["madam", "apple", "level", "world", "racecar"]

# Use the filter() function to select elements from 'words' that are palindromes.
# The lambda function (lambda w: w == w[::-1]) checks if a word (w) is equal to its reverse.
#   w[::-1] creates the reverse of the string w using slicing (start:end:step, with -1 step).
#   w == w[::-1] returns True if the word is a palindrome, False otherwise.
# filter() returns a filter object containing only the words that satisfy the condition (True).
# list() converts this filter object into a new list named 'palindromes'.
# 'palindromes' will contain ["madam", "level", "racecar"].
# Use: This efficiently identifies and collects all palindromic words from the list.
palindromes = list(filter(lambda w: w == w[::-1], words))

# Print the final result, including a descriptive string and the 'palindromes' list.
# This outputs: Palindrome words: ['madam', 'level', 'racecar']
# Use: This displays the output of the filtering operation.
print("Palindrome words:", palindromes)"""


#function Problems
"""def check_even_odd(num):
    if num % 2 == 0:
        print(f"{num} is Even")
    else:
        print(f"{num} is Odd")

# Example usage
number = int(input("Enter a number: "))
check_even_odd(number)"""

#Function to find the largest among three numbers
"""def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
# Example usage
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
largest = largest_of_three(num1, num2, num3)
print(f"The largest number among {num1}, {num2}, and {num3} is {largest}.")"""

#Function to check prime number
"""def is_prime(n):
    # Step 1: Check if the given number 'n' is less than or equal to 1
    # Because 0, 1, and all negative numbers are NOT prime numbers
    # Example: n = 1 → returns False (since 1 is not prime)
    
    if n <= 1:
        return False

    # Step 2: Use a for loop to check divisibility of 'n'
    # We only need to check divisors up to the square root of 'n'
    # Reason: If n = a * b, then one of them must be <= √n
    # Example: n = 36 → √36 = 6 → we only need to check 2,3,4,5,6
    
    for i in range(2, int(n**0.5) + 1):
        # If n is divisible by i (i.e., remainder is 0)
        # then n is NOT a prime number
        # Example: n = 9, i = 3 → 9 % 3 == 0 → Not prime
        if n % i == 0:
            return False  # Return immediately since it's not prime

    # Step 3: If loop completes with no divisors found, n is prime
    # Example: n = 7 → no divisors found between 2 and √7 → returns True
    return True

# Step 4: Take input from the user
# Example: User enters 11
number = int(input("Enter a number: "))

# Step 5: Call the is_prime function with the given input
# and check whether it returns True or False
if is_prime(number):
    # If True → print that the number is prime
    print(f"{number} is a prime number.")
else:
    # If False → print that the number is NOT prime
    print(f"{number} is not a prime number.")"""


"""Example 1: Input = 7

n = 7
7 <= 1 → False → continue
Check divisors 2 to int(√7)+1 → 2 to 3
7 % 2 ≠ 0
7 % 3 ≠ 0
No divisors found → returns True
Output: 7 is a prime number.

Example 2: Input = 12

n = 12
12 <= 1 → False
Check divisors 2 to √12+1 → 2 to 4
12 % 2 == 0 → True → return False
Output: 12 is not a prime number."""

# Function to find prime numbers in a range
"""def prime_numbers(start, end):
    # Loop through each number in the given range
    for num in range(start, end + 1):
        # Prime numbers are greater than 1
        if num > 1:
            # Check if the number has any divisors other than 1 and itself
            for i in range(2, int(num**0.5) + 1):  # check up to square root of num
                if num % i == 0:  # if divisible, it's not prime
                    break
            else:
                # This 'else' runs only if no break happens (means number is prime)
                print(num)

# Example usage
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

print(f"Prime numbers between {start} and {end} are:")
prime_numbers(start, end)"""

#Types of variables in Python
"""1.Local Variables
Declared inside a function or block.
Used only within that function.
Destroyed once the function ends.

def my_function():
    x = 10   # Local variable
    print("Inside function:", x)

my_function()
print(x)"""  # Error: x is not defined

"""2. Global Variables
Declared outside of any function.
Can be accessed anywhere in the program (inside and outside functions).

x = 20  # Global variable
def show():
    print("Inside function:", x)

show()
print("Outside function:", x)"""

"""3.Nonlocal Variables (used in nested functions)
Declared inside a nested (inner) function.
Used to modify a variable in the outer function (but not global).

def outer():
    x = "outer value"
    def inner():
        nonlocal x   # This tells Python that we want to use the 'x' variable from the outer function
        x = "changed inside inner"  # Modifying the nonlocal variable 'x' defined in the outer function
    inner() # Calling the inner function to modify 'x' 
    print(x)  # This will print "changed inside inner" because the inner function modified the nonlocal variable 'x'
outer()"""  # This will print "changed inside inner" because the inner function modified the nonlocal variable 'x'

"""Output:
changed inside inner"""
#nonlocal allows the inner function to modify the variable from the outer function, not from the global scope.

"""4. Instance Variables (used in classes)
Belong to objects (instances) of a class.
Defined using self inside methods."""

"""class Student:
    def __init__(self, name, age):
        self.name = name      # Instance variable
        self.age = age        # Instance variable

s1 = Student("Rizwan", 22)
print(s1.name)"""  # Accessing instance variable

"""5.Class Variables (used in classes)
Shared by all objects of a class.
Declared inside the class, but outside methods.
class Student:
    college = "Vignan"    # Class variable (shared by all)
    def __init__(self, name):
        self.name = name  # Instance variable

s1 = Student("Rizwan")
s2 = Student("Imran")

print(s1.college)  # same for all
print(s2.college)"""

"""| Type                  | Where Declared                    | Scope                      | Example Keyword |
| --------------------- | --------------------------------- | -------------------------- | --------------- |
| **Local Variable**    | Inside a function                 | Inside that function only  | —               |
| **Global Variable**   | Outside all functions             | Entire program             | `global`        |
| **Nonlocal Variable** | Inside inner function             | Outer (enclosing) function | `nonlocal`      |
| **Instance Variable** | Inside class methods using `self` | Specific object            | `self`          |
| **Class Variable**    | Inside class but outside methods  | Shared by all objects      | —               |"""



#Local scope and Global scope
"""In Python, scope refers to the region or part of a program where a variable is accessible or recognized.
There are mainly two important types of scope: Local Scope and Global Scope.

1.Local Scope
A local variable is created inside a function.
It is accessible only within that function.
Once the function finishes executing, the local variable is destroyed."""

"""def greet():
    message = "Hello, World!"   # local variable
    print(message)              # accessible inside the function

greet()
print(message)  # ❌ Error: message is not defined (outside the function)"""

#The variable message is local to the greet() function, so you can’t use it outside that function.

"""2. Global Scope
A global variable is created outside of any function.
It is accessible anywhere in the program, both inside and outside functions."""

"""name = "Rizwan"   # global variable
def display():
    print("Hello,", name)  # accessible inside function

display()
print("Name outside function:", name)  # accessible outside too"""
#The variable name is global, so it can be used anywhere in the code.

#Modifying Global Variables inside a Function
#To change a global variable inside a function, you must use the global keyword.

"""count = 10  # global variable
def update():
    global count
    count = count + 5  # modifying global variable
    print("Inside function:", count)

update()
print("Outside function:", count)"""

#Inside function: 15
#Outside function: 15


"""| Type of Variable | Declared             | Accessible                | Example   |
| ---------------- | -------------------- | ------------------------- | --------- |
| **Local**        | Inside a function    | Only inside that function | `message` |
| **Global**       | Outside any function | Anywhere in the program   | `name`    |"""


"""Here's a simple Library Management System project using Python functions. 

==> Features
==> Add Book
==> View Books
==> Search Book

==> Return Book
==> Delete Book
Menu-Driven Program"""

# List to store books
library = []

# Add Book Function
def add_book():
    book_name = input("Enter Book Name: ")
    library.append(book_name)
    print("Book Added Successfully!")

# View Books Function
def view_books():

    if len(library) == 0:
        print("No Books Available")
    else:
        print("\nAvailable Books:")
        for book in library:
            print(book)

# Search Book Function
def search_book():

    book_name = input("Enter Book Name to Search: ")

    if book_name in library:
        print("Book Found")
    else:
        print("Book Not Found")

# Issue Book Function
def issue_book():

    book_name = input("Enter Book Name to Issue: ")

    if book_name in library:
        library.remove(book_name)
        print("Book Issued Successfully")
    else:
        print("Book Not Available")

# Return Book Function
def return_book():

    book_name = input("Enter Book Name to Return: ")

    library.append(book_name)
    print("Book Returned Successfully")

# Delete Book Function
def delete_book():

    book_name = input("Enter Book Name to Delete: ")

    if book_name in library:
        library.remove(book_name)
        print("Book Deleted Successfully")
    else:
        print("Book Not Found")

# Main Menu Function
def main_menu():

    while True:

        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            issue_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            delete_book()

        elif choice == "7":
            print("Thank You!")
            break

        else:
            print("Invalid Choice")

# Program Starts Here
main_menu()









