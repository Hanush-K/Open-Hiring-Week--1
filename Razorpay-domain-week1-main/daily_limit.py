limit = 100000
used = int(input())
amount = int(input())

if amount > 0:
    if used + amount <= limit:
        print("Transaction Successful")
    else:
        print("Daily Limit Exceeded")
else:
    print("Invalid Amount")
