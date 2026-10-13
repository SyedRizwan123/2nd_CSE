# Missing number
"""numbers = [1, 2, 3, 5, 6]
# This list contains numbers from 1 to 6,
# but number 4 is missing.
n = 6
# 'n' represents the largest number in the expected sequence.
# Since we expect numbers from 1 to 6, n = 6.
missing = n * (n + 1) // 2 - sum(numbers)
print("The missing number is ", missing)"""

"""numbers = [1, 2, 3, 5, 6]
for i in range(1,7):
    if i not in numbers:
        print(i)"""
        
#List comprehension = create a new list by looping over an existing sequence, optionally applying a condition.
"""Basic syntax

[expression for item in iterable]

For example:

[x * 2 for x in numbers]"""

#Suppose we want to create a list of squares:
"""numbers = [1, 2, 3, 4, 5]
squares = []
for num in numbers:
    squares.append(num * num)
print(squares)"""


"""numbers=[2,3,4,5,6]
print([x * 2 for x in numbers])"""


# Create a list containing numbers from 1 to 5
"""numbers = [1, 2, 3, 4, 5]

# Create a new list called 'squares'
# For every 'num' in the numbers list,
# calculate num * num and put the result into squares.
squares = [num ** 2 for num in numbers]
print(squares)"""

#Example:2 imagine you have 5 students:
#Rahul,Anil,Priya,John,Sara
#You want to create a new list containing the length of each student's name.
#Normally:
"""names = ["Rahul", "Anil", "Priya", "John", "Sara"]
lengths = []
for name in names:
    lengths.append(len(name))
    
print(lengths)"""

"""names = ["Rahul", "Anil", "Priya", "John", "Sara"]
# Create a new list called 'lengths'
#
# for name in names:
#     Take one student name at a time from the 'names' list.
#
# len(name):
#     Find the number of characters in that student's name.
#
# The calculated length is automatically added
# to the new 'lengths' list.

lengths = [len(name) for name in names]
print(lengths)"""

#List Comprehension with if
#Suppose we want only even numbers.

#Normal approach:
"""numbers = [1, 2, 3, 4, 5, 6]
even=[]
for i in numbers:
    if i%2==0:
        even.append(i)
print(even)"""    

#Using list comprehension:
#Syntax:
    #[expression for item in iterable if condition]
# Create a list containing numbers from 1 to 6
"""numbers = [1, 2, 3, 4, 5, 6]
# Create a new list called 'even_numbers'
#
# for num in numbers:
#     Take one number at a time from the 'numbers' list.
#
# if num % 2 == 0:
#     Check whether the number is even.
#
# If the condition is True, 'num' is added to
# the new 'even_numbers' list.

even_numbers = [num for num in numbers if num % 2 == 0]

# Print the final list containing only even numbers
print(even_numbers)"""

# Move all zeros to the end of the list

numbers = [0, 1, 0, 3, 12, 0, 5]
result = []
# Create an empty list.
# We will add only the non-zero numbers to this list.
# Current result:
# []
for num in numbers:
    if num != 0:
            # Check whether the current number is NOT equal to 0.
            #
            # If num is 0 → condition is False → don't add it.
            # If num is not 0 → condition is True → add it.
    
        result.append(num)
            
result += [0] * numbers.count(0)
print(result)