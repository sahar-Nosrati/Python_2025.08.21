def test1():
 print(1.1)
#  print(1.2)  #IndentationError: unexpected indent  
 
# def test2():
#   print(2.1)
#   print(2.2)    

# test1()  
# test2()


# print("Hello, world!")
# print(int("12.3")) #ValueError: invalid literal for int() with base 10: '12.3'

# Variable Declaration
age = 1
name = "abc"
is_student = True

# Constant Declaration
PI = 3.14159
# PI # = 3.14159


# # Function Definition
# def calculate_multiplied_numbers (number1, number2):
#    return number1 * number2

# # Class Definition
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.name = name

#         self.age = age


# print(calculate_multiplied_numbers(4,4))

# javad_javadi = Student("Javad", 26);
# print(javad_javadi.age)
# print(javad_javadi.name)


##javascript
# # Constant Declaration
# const PI = Math.PI;
# # Function Definition
# function calculateArea(radius) {
#     return PI * radius * radius;
# }
# # Class Definition
# class Student {
#     constructor(name, age) {
#         this.name = name;
# this.name = name;

#         this.age = age;
#     }
# }

# # Type Checking
# print(type(age))        # <class 'int'>
# print(type(name))       # <class 'str'>
# print(type(is_student)) # <class 'bool'>

# # Dynamic Typing
# x = 10          # Initially an integer
# print(type(x))  # <class 'int'>
# x = "Hello"     # Now a string
# print(type(x))  # <class 'str'>

# # Using Variables in Expressions
# length = 5
# width = 3
# area = length * width
# print("Area:", area)  # Output: Area: 15

# # Reassigning Variables
# counter = 1
# counter += 1
# print("Counter:", counter)  # Output: Counter: 2

# # Boolean Variables
# is_valid = False
# if is_valid:
#     print("Valid!")  # Output: valid!
# else:
#     print("Invalid!")  # Output: Invalid!

# result = "Valid!" if is_valid else "Invalid!"
# print(result)
   
# # List and Dictionary Variables
# fruits = ["a", "b", "c"]
# person = {"name": "a", "age": 1}

# person["last_name"] = "Farhadi"

# print(fruits[0])        # Output: a
# print(person["name"])   # Output: a
# print(person["last_name"])   # Output: Farhadi


#Python allows us to assign values to multiple variables in one line, make sure the number of variables matches the number of values, or else we will get an error(ValueError)

# x, y, z = "a", "b", "c"
# print(x, y, z)

# x, y, z = "a", "b", "c", "d"
# print(x, y, z) #ValueError: too many values to unpack (expected 3)

# x, y, z = "a", "b"
# print(x, y, z) #ValueError: not enough values to unpack (expected 3, got 2)

# x = y = z = "a"
# print(x, y, z)

# # unpack a collection: If we have a collection of values in a list, tuple, ... . Python allows us to extract the values into variables. This is called unpacking
# fruits = ["a", "b", "c"]
# x, y, z = fruits
# x, y, z = fruit

# print(x, y, z)

# print(1 + "1") #TypeError: unsupported operand type(s) for +: 'int' and 'str'

# x = "a"
# y = "b"
# z = "c"
# print(x , y, z)  #a b c
# #     -The print function, when given multiple arguments separated by commas, prints each argument separated by a space by default
# print(x + y + z) # abc


# The global keyword: Normally, when we create a variable inside a function, that variable is local, and can only used inside that function, to create a global variable inside a function, we can use the global keyword
# To change the value of a global variable inside a function, refer to the variable by using the global keyword
# def my_func():
#     global x
#     x = "In Python, using the global keyword inside a function allows you to modify a global variable, but it does not automatically create it. You need to call the function my_func() before trying to print x to ensure that x is defined"

# my_func()
# print(x)