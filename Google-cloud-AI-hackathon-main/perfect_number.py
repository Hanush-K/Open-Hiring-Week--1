n = int(input("Enter a number: "))
total = 0

# Add the positive factors smaller than n.
for i in range(1, n // 2 + 1):
    if n % i == 0:
        total += i

if n > 1 and total == n:
    print("Perfect number")
else:
    print("Not a perfect number")
