n = int(input("Enter a number: "))
total = 0

# The factorial of 0 is 1.
for digit in str(abs(n)):
    factorial = 1
    for i in range(1, int(digit) + 1):
        factorial *= i
    total += factorial

if total == n:
    print("Strong number")
else:
    print("Not a strong number")
