#Casting
x = str(3) # it writes '3
y = int(3)
z = float(3)

#Get the type
x = 5
y = "John"
print(type(x))
print(type(y))

#Case-sensitive
a = 4
A = "Sally"
#A will not overwrite a


#Variable names
#A variable name must start with a letter or the underscore character
#A variable name cannot start with a number
#A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
#Variable names are case-sensitive (age, Age and AGE are three different variables)
#A variable name cannot be any of the Python keywords.
myvar = "John"
my_var = "John"
_my_var = "John"
myVar = "John"
MYVAR = "John"
myvar2 = "John"

#Multi Words Variable Names
#Camel case
myVariableName = "John"
#Pascal case
MyVariableName = "John"
#Snake case
my_variable_name = "John"


#Assign multiple values to multiple Variables
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)
#Output multiple variables
print(x, y, z) #or print(x + y + z)

#Assign 1 value to multiple variables x, y, z = "Orange"


#Unpack a collection
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)

#! a string cannot be added to a number

#Global variables(Variables that are created outside of a function)
x = "awesome"

def myfunc():
  x = "fantastic"
  print("Python is " + x)

myfunc()

print("Python is " + x)

#Global Keyword(variable belongs to the global scope)
def myfunc():
  global x
  x = "Fantastic"
  myfunc()
print("Python is " + x)
#2nd example
x = "awesome"

def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)