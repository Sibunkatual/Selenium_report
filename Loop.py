#print 1 to 100 using loop
for i in range(1, 101):
    print(i)

# print even numbers from 1 to 100
for i in range(2, 101, 2):
    print(i)

# print odd numbers from 1 to 100
for i in range(1, 101, 2):
    print(i)
# print multiplication table of a number
num = int(input("Enter a number to print its multiplication table: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
# print sum of first n natural numbers
n = int(input("Enter a number to calculate sum of first n natural numbers: "))
sum_n = 0
for i in range(1, n + 1):
    sum_n += i
print(f"Sum of first {n} natural numbers is: {sum_n}")
# print factorial of a number
num = int(input("Enter a number to calculate its factorial: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print(f"Factorial of {num} is: {factorial}")
# print Fibonacci series up to n terms
n = int(input("Enter number of terms for Fibonacci series: "))

a, b = 0, 1
print("Fibonacci series:")
for _ in range(n):
    print(a)
    a, b = b, a + b
# check if a number is prime
num = int(input("Enter a number to check if it is prime: "))
is_prime = True
if num <= 1:
    is_prime = False
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
if is_prime:
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")
# while loop to print numbers from 1 to 10
i = 1
while i <= 10:
    print(i)
    i += 1
marks.append(M)
sorted_marks = sorted(marks)    
print("Sorted marks: ", sorted_marks)


