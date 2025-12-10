# Creating a Python scripts
# Running the python scripts - Python Shell , The terminal way
# Creating Variables in Python

# Data Types
# Type Annotations
# Functions in Python

# Running the python 
# Python Shell

# The terminal way

print("Hello, Class welcome to Module 3")

# Creating Variables in Python

student:str = "Susan"

grade:int = 95

print(student, grade)


# Data Types
# Integers - Whole numbers without decimals
numbers: int = 67

# Floating point numbers - numbers with decimals
decimal: float = 8.9

# Strings - Text Characters
first_name: str = "Jeff"

# Boolean 
active: bool = False

# List - An ordered collection of items
fruits:list = ["Apples", "Grapes", "Bananas", "Melons"]

# Tupel - it is like a list but cannot be changed (immutable)
coordinates = (1.5,3.4)

# set -  it is an unordered collection of items - it is unique
unique: set = {1,2,3,4,5}

# A Dictionary stores data in keys & values 
data: dict = {
    "student": "Fridah",
    "Grade": 92
}

# Verifying Data Types
verified_data_type = type(data)

print(verified_data_type)


# Type Annotations - type hints

# Tells python - other developer  what data type of a variable being used

last_name: str = "Mwaura"
grade: int = 98


# Functions in Python
# What is a function - a block of code that performs reusable task

# Syntax of a function in python
def nameOfFunction ():
    return

# Create a function that reverses a string

def reverse_string(params):
    # Create an empty variable to hold the reveresed string
    string:str = ""
    # for loop 
    for i in params:
        string = i + string
    

    return string

string_to_be_reversed = "Brian"
result = reverse_string(string_to_be_reversed)
print(result)

# Control Flow (if, elif, else)
# Create a function that decides what time of the day a specific time is = 24hrs 

# from 5:00 to 12:00 - Morning
# from 12:00 to 16:00 - Afternoon
# from 16:00 to 21:00 - Evening
# else any remaining time - Night

def timeOfDay(hours):
    if 5 <= hours < 12:
        return "Morning"
    elif 12 <= hours < 16:
        return "Afternoon"
    elif 16 <= hours < 21:
        return "Evening"
    else:
        return "Night"
    
results = timeOfDay(10)
print(f"Derick, Good {results}")
    