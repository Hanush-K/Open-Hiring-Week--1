n = int(input())
total = 0
success = 0
failed = 0

for i in range(n):
    amount = float(input())

    if amount > 0:
        total += amount
        success += 1
    else:
        failed += 1

print("Total Amount:", total)
print("Successful Transactions:", success)
print("Failed Transactions:", failed)
