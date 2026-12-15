"""class Student:
    def __init__(self, name, age):  # constructor
        self.name = name            # instance variable
        self.age = age

s1=Student("Ram", 25)   # object creation → __init__ runs automatically
print(s1.name)
print(s1.age)

s2=Student("Joythi", 20)
print(s2.name)
print(s2.age)"""

class Student:
    pass   # pass means the class currently has no attributes or methods

"""s1 = Student()   # works fine, but no variables initialized
s2= Student()
# Creating instance variables and assigning values
s1.name = "Ram"
s1.age = 25

# Accessing instance variables
print(s1.name)
print(s1.age)"""

"""class Student:
    def __init__(self, name, age):
        self.name = name   # instance variable
        self.age = age
    
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        
s1=Student("Raju", 24)
s1.display()"""


#instance methods
# Creating a Class named Mobile
# Class is a blueprint/template
"""class Mobile:
    # Constructor Method
    # Executes automatically whenever an object is created
    def __init__(self, Model, Camera):
        # Store model name inside object
            self.Model = Model
        
            # Store camera details inside object
            self.Camera = Camera
    # Instance Method
        # Used to make a call
    def make_call(self, number):

        # Display calling message
        print("Calling...{}".format(number))

#Creating Object
mobile_obj=Mobile("Samsung","34MP")
#print(mobile_obj)
Internally:
mobile_obj
-------------
Model = Samsung
Camera = 64MP

What Happens Internally?
Python automatically does:
  self.Model = "Samsung"
  self.Camera = "64MP"
and stores the values.
#Calling Method
mobile_obj.make_call("7981678436")"""

#Access Attributes
"""class Mobile:
    def __init__(self,model,camera):
        self.model=model   #instance variable
        self.camera=camera
mobile_obj = Mobile("Galaxy M51","64MP")
print(type(mobile_obj))
print(mobile_obj.model)
print(mobile_obj.camera)"""

"""class Mobile:
  def __init__(self,model):
    self.model=model
  
  def get_model(self):
    print(self.model)
mobile_obj = Mobile("Galaxy M51")
mobile_obj.get_model()"""

#Updaating Attributes
class Mobile:
  def __init__(self,model):
    self.model=model
  
  def update_model(self,model):
    self.model=model

mobile_obj = Mobile("Galaxy M51") 
print(mobile_obj.model)
mobile_obj.update_model("Galaxy J7")
print(mobile_obj.model)





