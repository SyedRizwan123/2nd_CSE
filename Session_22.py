#declaring empty tuple
"""tuple1= ()
print(type(tuple1))
print("tuple1:", tuple1,len(tuple1))"""


#single element tuple must have a traling comma
"""tuple3=(1,)      #tuple3=(1) will throw a syntax error
print("tuple3:", tuple3)
print("tuple3:", type(tuple3))"""

#tuple operations: Limited since unlike list, tuple are immutable
"""tuple4=(1,2,3)
print("tuple4:", tuple4, len(tuple4))"""

#you can index tuple just like lists
"""tuple4=(1,2,3)
print("tuple4:", tuple4[0],tuple4[1],tuple4[2])"""

#You can slice tuples just like lists
"""tuple4=(1,2,3)
print("tuple4:", tuple4[0:2], tuple4[0:3])"""

#You can also nest tuples like lists
"""tuple5=(1,2,3),(4,5,6)
print("tuple5:", tuple5, len(tuple5))
print("tuple5[1][2]:", tuple5[1][2])"""

#converted into List
"""my_tuple=(1,2,3,4,5)
print(my_tuple)
print(type(my_tuple))

my_list=list(my_tuple)
print(my_list)
print(type(my_list))"""

"""a,b,c=10,7,8
print(c)"""

#tuple packing and unpacking
#tuple packing and unpacking is a way to assign multiple values to multiple variables in a single statement
#tuple packing
"""tuple7= 1,2,3   #(1,2,3)
print(type(tuple7))
print(tuple7)

#tuple unpacking
x,y,z=tuple7
print("tuple unpacking:", x,y,z)"""

#we can convert list in tuples
"""tuple6=tuple([1,2,3])
print(type(tuple6))
print("tuple6:", tuple6, len(tuple6))"""

# Define the two tuples
"""t1 = (1, 2, 3)
t2 = (4, 5, 6)

# Concatenate the two tuples using the '+' operator
concatenated_tuple = t1 + t2

# Print the original tuples and the result
print(f"Original tuple t1: {t1}")
print(f"Original tuple t2: {t2}")
print(f"The concatenated tuple is: {concatenated_tuple}")"""

# Define the tuple of numbers
nums = (1, 2, 3, 2, 4, 2, 5)

# Find the index of the first occurrence of 3 using the .index() method
# This method returns the index of the first matching item.
index_of_3 = nums.index(3)

# Count how many times 2 occurs using the .count() method
# This method returns the total number of occurrences of an item in the tuple.
count_of_2 = nums.count(2)

# Print the results
print(f"The index of the first occurrence of 3 is: {index_of_3}")
print(f"The number of times 2 occurs is: {count_of_2}")

#Repeating Elements: Given colors = ("red", "blue"),repeat it 3 times using *.
# Define the original tuple with colors
colors = ("red ", " blue")

# Repeat the tuple 3 times using the * operator.
# The result is a new tuple with the original elements repeated in sequence.
repeated_colors = colors * 3
repeated_element = colors[0] * 3

print(repeated_colors)
print(repeated_element)