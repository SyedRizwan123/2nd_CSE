
"""my_dict={}   #create a new dictionory
my_dict["key1"] = "value1"
my_dict["key2"] = 99
my_dict["key3"] = "Syed"   #overriding existing value
#Accessing a noneexistent key will raise "KeyError" (see dict.get(.).) for workaround):
print(my_dict['key4'])"""

#Deleting a key-value pair: del dict[key]
"""my_dictn={"key1":"value1","key2":99, "keyx":"valuex"}
del my_dictn["keyx"]
print(my_dictn)"""

#Dictonary mutable
"""my_dict={"ham":"good", "carrot":"Semi good"}
my_other_dict=my_dict
print(my_other_dict)"""

"""my_other_dict["carrot"] = "Super tasty"   #replace in semi good
print(my_other_dict)
print(my_dict)"""

"""my_other_dict["sausage"]="best ever"     #cretaing a new key
print(my_other_dict)"""

#print(f"{my_dict=}\n other:{my_other_dict}")
#print(f"equals: {my_dict==my_other_dict}")

#dict.get: Returns None if key is not in dict. However, you can also specify default return value which will be returned if key is not present in the dict.
"""my_dict={"a":1, "b":2, "c":3}
#value_of_d=my_dict.get("d")
value_of_d = my_dict.get("d", "my default value")
print(value_of_d)"""

# Create a dictionary using dict() constructor
# Keys = "food", "drink", "sport"
# Values = "ham", "beer", "football"
"""my_dict = dict(food="ham", drink="beer", sport="football")
# Print the dictionary before removing anything
print(f"dict before pops: {my_dict}")  
# Output: dict before pops: {'food': 'ham', 'drink': 'beer', 'sport': 'football'}

# pop("drink") removes the key "drink" from the dictionary
# It also returns the value associated with "drink" → "beer"
food = my_dict.pop("drink")
print(f"food:{food}")  
# Output: food:beer
# Now the dictionary no longer has the "drink" key

print(my_dict)  
# Output: {'food': 'ham', 'sport': 'football'}"""

#dict.setdefault: its a one of the command
#Return the value of key defined as first parameter. if the key is not present in the dict, adds key with default value (second parameter)
"""my_dict={"a":1,"b":2,"c":3}
print(my_dict)
a=my_dict.setdefault("a","my default value")
d=my_dict.setdefault("d", "my default value")
print(a)
print(d)"""

#dict.update: Merge two dicts  (its like append))
"""dict1={"a":1, "b":2,}
#print(dict1)
dict2={"c":3}
dict1.update(dict2)
print(dict1)"""

#we can also give list values to key
"""good_dict={"mykey": ["python", "is","still", "cool"]}
print(good_dict)"""

#Count Word Occurrences in a Sentence using Dictionary"
# Define a string (sentence) in which we want to count word occurrences
"""sentence = "python is easy and python is powerful"
# Create an empty dictionary to store words as keys and their counts as values
word_count = {}
# Loop through each word in the sentence after splitting it by spaces
for word in sentence.split():  
    # sentence.split() → splits the sentence into ['python', 'is', 'easy', 'and', 'python', 'is', 'powerful']
    # For each word, get its current count from the dictionary
    # If the word is not found, default value 0 is returned
    # Then we add 1 to the count
    word_count[word]=word_count.get(word, 0) + 1  # word_count.get(word, 0) fetches the current count of 'word' from 'word_count'.
print(word_count)"""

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
print(result)"""

"""def my_name():
    print("Hello Python")

my_name()
my_name()"""

#Function with Arguments
"""
1. Arguments are the value we pass to a function.
2. They can be positional or Keyword arguments.
"""

def add(a,b):
    print(a+b)
#add(5,6)   #positional Arguments
add(b=6,a=7)  #Keyword Arguments