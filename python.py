#string

name = "Sibun"

nameshort = name[:3] # Slicing the 0th  first three characters
                     # last index is excluded
                     # So it will print index 0,1,2

print(nameshort)
print(len(name))

print(name[-4:-1])
         # Slicing last four characters-
print(name[1:4])   # Slicing last four characters to end   

print(name[:4])   # Slicing with step count 2
print(name[::2])  # Slicing with step count 2

#string functions

name="Sibun"
print(len(name))  # length of string
print(name.endswith("n")) # check string ends with n
print(name.count("i"))  # count of i in string
print(name.startswith("S")) # check string starts with S
print(name.capitalize()) # capitalize first letter
print(name.upper())  # convert to upper case
print(name.lower())  # convert to lower case
print(name.replace("S","T")) # replace S with T
print(name*3)  # repeat string 3 times

# escape sequences
print("Hello \n World") # new line
print("Hello \t World") # tab space
print("Hello \\ World") # backslash
print('Hello \' World') # single quote
print("Hello \" World") # double quote
print("Hello \r World") # carriage return
print("Hello \b World") # backspace
print("Hello \f World") # form feed
print("Hello \v World") # vertical tab
print("Hello \a World") # alert/bell
print("Hello \0 World") # null character
print("C:\\Users\\Sibun") # file path
print(r"C:\Users\Sibun") # raw string
print("""Hello
      
World""") # multi line string   
print('''Hello
World''') # multi line string   
print("Hello " + "World") # string concatenation
print("Hello " * 3) # string repetition
print("World" in "Hello World") # check substring
print("Python".isalpha()) # check if all characters are alphabetic
print("12345".isdigit()) # check if all characters are digits
print("  Hello World  ".strip()) # remove leading and trailing spaces
print("Hello World".find("World")) # find substring index
print("Hello World".index("World")) # find substring index
print("Hello World".split(" ")) # split string into list
print(" ".join(["Hello", "World"])) # join list into string

# exercise: Get user input and print a formatted string
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
age = input("Enter your age: ")
print(f"Hello, my name is {first_name} {last_name} and I am {age} years old.")


