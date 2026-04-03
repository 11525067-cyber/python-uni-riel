#Strings are arrays
#Python does not have a character data type, 
#a single character is simply a string with a length of 1.
a = "Hello, World!"
print(a[1]) #Print "e
#get the first char
txt = "Hello World" 
x = txt[0]
txt[0]

#Looping through a string
for x in "banana":
    
    print(x, end='') #loop on the same line


#String length
a = "Hello, World!"
print(len(a))

#Check string
txt = "The best things in life are free!"
print("free" in txt)

#if statement
if "free" in txt:
    print("Yes, 'free' is present")

#check if not
print("expensive" not in txt)

#if statement
txt = "The best things in life are free!"
if "expensive" not in txt:
  print("No, 'expensive' is NOT present.")

#Slicing strings
#get position 2 to 5
b = "Hello, World"
print(b[2:5])

#Slice from the start
print(b[:5])

#Slice to the end
print(b[2:])


#Negative indexing(sstart the slice from the end of the string)
b = "Hello, World!"
print(b[-5:-2])



#MODIFYING STRINGS

#Upper case
a = "Hello, World!"
print(a.upper())
#Lower case
print(a.lower())

#Remove whitespace(Whitespace is the space before and/or after the actual text)
a = " Hello, World! "
print(a.strip()) #returns "Hello, World"

#Replace string
a = "HHHHHHHH!"
print(a.replace("H", "J")) #results in JJJJJJJJ!

#Split string
a = "Hello, World!"
print(a.split(",")) # "," is the seperator

#String concatenation
a = "Hello"
b = "World"
c = a + " " + b #add a space betweem them
print(c)


#STRING FORMAT

#F-Strings
#Simply put an f in front of the string lateral and
#add {} as placeholders for variables and other operations
age = 36
txt = f"My name is John, I am {age}"
print(txt)

#Placeholders and modifiers
#A modifier is included by adding a colon : followed by a legal formatting 
# type, like .2f which means fixed point number with 2 decimals
price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)
# place holders can also perform math operation
txt = f"The price is {20 * 59} dollars"
print(txt)



#ESCAPE CHARACTER (\)(insert characters which are illegal)
txt = "We are the so-called \"Vikings\" from the north"
print(txt)

#ESCAPE CHARACTERS
#\'	Single Quote	
#\\	Backslash	
#\n	New Line	
#\r	Carriage Return	
#\t	Tab	
#\b	Backspace	
#\f	Form Feed	
#\ooo	Octal value	
#\xhh	Hex value


#STRING METHODS
#capitalize()	Converts the first character to upper case
#casefold()	Converts string into lower case
#center()	Returns a centered string
#count()	Returns the number of times a specified value occurs in a string
#encode()	Returns an encoded version of the string
#endswith()	Returns true if the string ends with the specified value
#expandtabs()	Sets the tab size of the string
#find()	Searches the string for a specified value and returns the position of where it was found
#format()	Formats specified values in a string
#format_map()	Formats specified values in a string
#index()	Searches the string for a specified value and returns the position of where it was found
#isalnum()	Returns True if all characters in the string are alphanumeric
#isalpha()	Returns True if all characters in the string are in the alphabet
#isascii()	Returns True if all characters in the string are ascii characters
#isdecimal()	Returns True if all characters in the string are decimals
#isdigit()	Returns True if all characters in the string are digits
#isidentifier()	Returns True if the string is an identifier
#islower()	Returns True if all characters in the string are lower case
#isnumeric()	Returns True if all characters in the string are numeric
#isprintable()	Returns True if all characters in the string are printable
#isspace()	Returns True if all characters in the string are whitespaces
#istitle()	Returns True if the string follows the rules of a title
#isupper()	Returns True if all characters in the string are upper case
#join()	Joins the elements of an iterable to the end of the string
#ljust()	Returns a left justified version of the string
#lower()	Converts a string into lower case
#lstrip()	Returns a left trim version of the string
#maketrans()	Returns a translation table to be used in translations
#partition()	Returns a tuple where the string is parted into three parts
#replace()	Returns a string where a specified value is replaced with a specified value
#rfind()	Searches the string for a specified value and returns the last position of where it was found
#rindex()	Searches the string for a specified value and returns the last position of where it was found
#rjust()	Returns a right justified version of the string
#rpartition()	Returns a tuple where the string is parted into three parts
#rsplit()	Splits the string at the specified separator, and returns a list
#rstrip()	Returns a right trim version of the string
#split()	Splits the string at the specified separator, and returns a list
#splitlines()	Splits the string at line breaks and returns a list
#startswith()	Returns true if the string starts with the specified value
#strip()	Returns a trimmed version of the string
#swapcase()	Swaps cases, lower case becomes upper case and vice versa
#title()	Converts the first character of each word to upper case
#translate()	Returns a translated string
#upper()	Converts a string into upper case
#zfill()	Fills the string with a specified number of 0 values at the beginning