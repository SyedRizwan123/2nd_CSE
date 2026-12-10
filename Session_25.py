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
print_coordinate(5,8)"""

# we can pass the parameters in any order
"""def print_coordinate(y=8, x=5):
    print('Coordinates  (',x,',',y,')')  
print_coordinate(10,7)"""

#Returning values: return statement is used to send a value back to the caller of the function.
# It allows a function to produce an output that can be used later in the program.
#Example: A function that calculates the square of a number and returns the result.

#The difference between print and return is 
# that print displays the output to the console, while return sends the value back to the caller for further use in the program.
"""def isEven(x):
    print("checking whether number is even or not")
    if x%2==0:
        return True
    else:
        return False
print('2 is even:', isEven(2))"""

"""def addition(a,b):
    return a+b

result = addition(2,3)
print(result)"""

#Returning multiple values:unlike several other languages python allows you to return multiple values
def squareandcube(x):
    return x*x, x*x*x
#x2=squareandcube(3)
#x2,x3=squareandcube(3) 

#print(x3)
#print(x2)
#print(x2)
#print(type(x2))

#functions are objects
#here object means that we can assign a function to a variable, pass it as an argument to another function, or return it from another function.
"""def squareandcube(x):
    return x*x,x*x*x
my_fun = squareandcube    #Here my fun is Object and squareand cube is function, if we give squareandcube(3) my_fun will change as variable
x2,x3=my_fun(3)
print('3 square is:',x2)
print('3 cube is:',x3)"""

"""In Python, functions are first-class objects, 
which means you can pass a function as an argument to another function"""
"""def add(a,b):
    print(a+b)
add(10,20)"""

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
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def calculator(operation, x, y):
    return operation(x, y)

print(calculator(add, 10, 5))
print(calculator(multiply, 10, 5))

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

#function inside a function (nested function)
#Simple Example
# Outer function
"""def outer():
    # Inner function
    def inner():
        print("I am Inner Function")
    print("I am Outer Function")
    inner()  # Call the inner function
outer() """# Call the outer function to execute the code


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
users = {}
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
        print("\n--- MAIN MENU ---")
        print("1. Sign Up")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")   
        
        if choice == '1':
            signup()
        elif choice == '2':
            login()
        elif choice == '3':
            print("Exiting the program. Goodbye!")
            break  # Exit the loop and end the program
        else:
            print("Invalid choice! Please try again.")

# Run the program
main()










