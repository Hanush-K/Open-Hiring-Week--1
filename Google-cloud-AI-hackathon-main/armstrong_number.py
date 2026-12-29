n = int(input("Enter a number: "))
digits = len(str(abs(n)))
temp = n
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

if total == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
