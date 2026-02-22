def avg(): #function definition
    """Returns the average of a list of numbers."""
    numbers = [10, 20, 30, 40, 50]
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    return average
print("Average:", avg())  #function call

def factorial(n):  #function definition
    """Returns the factorial of a number n."""
    if n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
print("Factorial of 5:", factorial(5))  #function call

# function with default argument
def greet(name="Guest"):
    """Greets a person with the given name."""
    return f"Hello, {name}!"
print(greet())  #function call with default argument
print(greet("Alice"))  #function call with provided argument
# function with keyword arguments
def introduce(name, age):

    """Introduces a person with their name and age."""
    return f"My name is {name} and I am {age} years old."
print(introduce(age=25, name="Bob"))  #function call with keyword arguments
# function with variable number of arguments
def sum_all(*args):
    """Returns the sum of all provided numbers."""
    return sum(args)
print("Sum of numbers:", sum_all(1, 2, 3, 4, 5))  #function call with variable arguments
# recursive function to calculate Fibonacci number
def fibonacci(n):
    """Returns the nth Fibonacci number."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
print("Fibonacci of 6:", fibonacci(6))  #function call


def goodDay(name, ending="Thank you!"):
    """Returns a good day message for the given name."""
    return f"Have a good day, {name}!"
print(goodDay("John"))  #function call with default argument
print(goodDay("John", ending="See you later!"))  #function call with provided argument
print(goodDay(name="Alice", ending="Take care!"))  #function call with keyword arguments
print(goodDay(ending="Best wishes!", name="Bob"))  #function call with keyword arguments
print(goodDay("Eve", ending="Have a great day!"))  #function call with provided argument
print(goodDay("Charlie"))  #function call with default argument
print(goodDay(name="Diana"))  #function call with keyword argument
print(goodDay("Frank", ending="Enjoy your day!"))  #function call with provided argument
print(goodDay(ending="Stay safe!", name="Grace"))  #function call with keyword arguments
print(goodDay("Hannah", ending="All the best!"))  #function call with provided argument
print(goodDay("Ian"))  #function call with default argument
print(goodDay(name="Jack", ending="Have fun!"))  #function call with keyword arguments



    
     