"""Here's a simple Library Management System project using Python functions. 

==> Features
==> Add Book
==> View Books
==> Search Book
==> Issue Book
==> Return Book
==> Delete Book
Menu-Driven Program"""

# List to store books
"""library = []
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
        
main_menu()"""

"""Exception Handling in Python
In programming, errors can occur at runtime.
These errors can cause the program to stop suddenly."""

#Example:
"""num1 = int(input("Enter first number: "))  #10
num2 = int(input("Enter second number: "))   #0
print("Division:", num1 / num2)"""

"""Exception Handling Keywords
a) try
The block where you write code that may raise an exception.

b) except
The block that catches and handles the exception.

c) else
Executes only if no exception occurs in the try block.

d) finally
Always executes whether an exception occurs or not (used for cleanup).

e) raise
Used to manually raise an exception."""

#The try block contains the code that might raise an exception, and the except block contains the code that runs if an exception occurs."""
"""
try:
    print(x)
except:
    print("plz define the variable")"""

"""name = "Hello Vignan"
try:
    print(name)
except:
    print("plz defined a name variable")"""
    
    
"""try:
    print(x)
except NameError:
    print("Variable x is not defined")
except:
    print("Something else went wrong")"""

#Else:You can use the else keyword to define a block of code to be executed if no errors were raised:
#In this example, the try block does not generate any error:
"""try:
    print("Hello")
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")"""

#Finally:The finally block, if specified, will be executed regardless if the try block raises an error or not.
"""try:
    #x=10
    print(x)
except:
    print("Something went wrong")
finally:
    print("plz defined x variable")"""

#Raise an exception: As a Python developer we can choose to throw an exception if a condition occurs.
#To throw (or raise) an exception, use the raise keyword.

#Raise an error and stop the program if x is lower than 0:
"""x = -1
if x < 0:
    raise Exception("Sorry, no positive numbers below zero")"""

"""def calculate_division(var1,var2):
    result=0
    try:
        result = var1/var2
    except ZeroDivisionError as ex1:
        print(f"Can't divide by zero:{ex1}")
    except Exception as ex2:
        print(f"Exception:{ex2}")
    
    return result"""

"""result1=calculate_division(3,3)
print(f"result1:{result1}")"""
"""
result2=calculate_division(3,"a")
print(f"result2: {result2}")"""

"""result3=calculate_division(3,0)
print(f"result3:{result3}")"""

#The enumerate () method adds a counter to an iterable and returns it in the form of an enumerating object. 
#This enumerated object can then be used directly for loops or converted into a list of tuples using the list() function.
"""my_list = ['A','B','C','D','E']
for i, item in enumerate(my_list):
    print(i,'->',item)"""

# ==========================================================
# LIBRARY MANAGEMENT SYSTEM
# ==========================================================
# Purpose:
# This project allows users to:
# 1. Add a Book
# 2. View Books
# 3. Search Book
# 4. Issue Book
# 5. Return Book
# 6. Delete Book
# 7. Exit Application
#
# Concepts Covered:
# Functions
# Lists
# Loops
# Conditional Statements
# Exception Handling
# User Input
# ==========================================================

# Empty list to store book names
"""library = []


# Function to add a new book
def add_book():

    try:# this try block will catch any exception generated inside it if exception occurs, 
        #it will jump to except block and execute the code there or if no exception occurs, 
        # it will execute the code in try block and skip except block
        
        # Take book name from user
        book_name = input("Enter Book Name: ")

        # Check whether user entered empty value
        if book_name.strip() == "":    #strip() removes any leading and trailing whitespace characters from the input string.
            # Manually raise exception
            
            #ValueError is a built-in exception in Python that is raised when a function receives an argument of the correct type but an inappropriate value., 
            # and the message "Book name cannot be empty" will be displayed when this exception is raised.
            raise ValueError("Book name cannot be empty") 

        # Add book to library list
        library.append(book_name)

        # Success message
        print("Book Added Successfully!")

    # Catch any exception generated inside try block
    except Exception as e: # this except block will catch any exception generated inside try block, 
                           #and the variable e will contain the details of the exception that occurred.
        # Display error message
        print("Error:", e)   # e is the variable that contains the details of the exception that occurred, and it will be printed as part of the error message.


# Function to display all books
def view_books():

    try:
        # Check whether library is empty
        if len(library) == 0:
            # If no books available
            print("No Books Available")
        else:

            # Display heading
            print("\nAvailable Books:")
            # Loop through each book
            for book in library:
                # Print current book
                print(book)
    # Handle unexpected errors
    except Exception as e:

        print("Error:", e)

# Function to search a book
def search_book():
    try:
        # Get book name from user
        book_name = input("Enter Book Name to Search: ")
        # Check whether book exists
        if book_name in library:
            print("Book Found")
        else:
            print("Book Not Found")

    except Exception as e:

        print("Error:", e)


# Function to issue a book
def issue_book():

    try:

        # Get book name from user
        book_name = input("Enter Book Name to Issue: ")

        # Check whether book is available
        if book_name in library:

            # Remove book from library
            library.remove(book_name)

            print("Book Issued Successfully")

        else:

            # Raise custom exception
            raise Exception("Book Not Available")

    except Exception as e:

        print("Error:", e)


# Function to return a book
def return_book():

    try:

        # Get book name from user
        book_name = input("Enter Book Name to Return: ")

        # Validate input
        if book_name.strip() == "":

            raise ValueError("Book name cannot be empty")

        # Add returned book back to library
        library.append(book_name)

        print("Book Returned Successfully")

    except Exception as e:

        print("Error:", e)


# Function to delete a book permanently
def delete_book():

    try:

        # Get book name from user
        book_name = input("Enter Book Name to Delete: ")

        # Check whether book exists
        if book_name in library:

            # Remove book
            library.remove(book_name)

            print("Book Deleted Successfully")

        else:

            raise Exception("Book Not Found")

    except Exception as e:

        print("Error:", e)


# Main Menu Function
# This function controls the entire application
def main_menu():

    # Infinite loop
    # Menu keeps displaying until user chooses Exit
    while True:

        try:

            # Display menu options
            print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
            print("1. Add Book")
            print("2. View Books")
            print("3. Search Book")
            print("4. Issue Book")
            print("5. Return Book")
            print("6. Delete Book")
            print("7. Exit")

            # Get user choice
            # int() converts string input into integer
            choice = int(input("Enter Your Choice: "))

            # If user selects Add Book
            if choice == 1:
                add_book()

            # If user selects View Books
            elif choice == 2:
                view_books()

            # If user selects Search Book
            elif choice == 3:
                search_book()

            # If user selects Issue Book
            elif choice == 4:
                issue_book()

            # If user selects Return Book
            elif choice == 5:
                return_book()

            # If user selects Delete Book
            elif choice == 6:
                delete_book()

            # If user selects Exit
            elif choice == 7:

                print("Thank You!")

                # Break stops while loop
                break

            # Invalid menu option
            else:

                print("Please Enter Choice Between 1 to 7")

        # Handles non-numeric input
        except ValueError:

            print("Please Enter Numbers Only")

        # Handles all other exceptions
        except Exception as e:

            print("Error:", e)


# ==========================================================
# Program Starts Here
# Calling main function
# ==========================================================
main_menu()"""

"""items = ['Lion','Apple','Rose']
categories = ['Animal','Fruit','FLower']
zipped = zip(items,categories)
print(list(zipped))"""


#Unzip
# Example lists
"""numbers = [1, 2, 3]
letters = ['a', 'b', 'c']
# Combining lists into a single iterable of tuples using zip
combined = zip(numbers, letters) #(1,a)(2,b)(3,c)
#print(list(combined))
# Unzipping the combined iterable
unzipped_numbers, unzipped_letters = zip(*combined)

# Printing the unzipped iterables
print("Unzipped numbers:", unzipped_numbers)
print("Unzipped letters:", unzipped_letters)"""

#file: In Python, file handling is a fundamental aspect of programming. 
#Python provides a straightforward way to work with files, allowing you to read from and write to files easily. 
#Here are some key concepts related to files in Python:

#File Reading Modes
#Python supports specifying the mode in which you wish to open the file.The following are the supported the modes.
# "r" for read only access
# "w" write only access, but creates a new file by overwritting any existing file

# create a file
"""with open("priw.txt", "w") as fptr:
    # give the file name
    fptr.write("Hi This is Ram")"""

#Append: If you want to add content to a file without deleting the old content, you can use the "a" mode.
#The "a" mode appends content at the end of the file
# open a file in append mode
"""with open('priw.txt',"a") as fptr:
    # Append some text to the file
    fptr.write("\nI am from Khammam")"""
    
#Read data
# open file in read mode
with open('priw.txt', "r") as fptr:
    # Read the entire content and store it inside text
    text = fptr.read()
    # print the file content
    print(text)



