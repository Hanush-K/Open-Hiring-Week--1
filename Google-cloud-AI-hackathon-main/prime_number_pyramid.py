rows = int(input("Enter the number of rows: "))
number = 2
lines = []

if rows <= 0:
    print("Enter a positive row count.")

for row in range(1, rows + 1):
    primes = []
    while len(primes) < row:
        is_prime = True
        i = 2
        while i * i <= number:
            if number % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            primes.append(str(number))
        number += 1
    lines.append("  ".join(primes))

# Centre each row using the width of the last row.
for line in lines:
    print(line.center(len(lines[-1])).rstrip())
