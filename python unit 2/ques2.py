#Factorial Using Recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter number: "))

if num < 0:
    print("Invalid number")
else:
    print("Factorial:", factorial(num))