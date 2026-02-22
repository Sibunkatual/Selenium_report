"""
factorial(1) = 1
factorial(2) = 2 * factorial(1) = 2 * 1 = 2
factorial(3) = 3 * factorial(2) = 3 * 2 = 6
factorial(4) = 4 * factorial(3) = 4 * 6
factorial(5) = 5 * factorial(4) = 5 * 24 = 120

factorial(n) = n * factorial(n-1) if n > 1 else 1
"""

def factorial(n):
    """Returns the factorial of a number n using recursion."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
n = int(input("Enter a number to compute its factorial: "))
print(f"Factorial of {n} is {factorial(n)}")

# print("Factorial of 5:", factorial(5))  #function call
# take input from the user using fuction
num = int(input("Enter a number to compute its factorial: "))
print(f"Factorial of {num} is {factorial(num)}")

