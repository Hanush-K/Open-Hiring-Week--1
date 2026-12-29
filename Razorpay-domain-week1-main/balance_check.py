balance = float(input())
amount = float(input())

if amount <= 0:
    print("Invalid Amount")
elif amount <= balance:
    balance -= amount
    print("Payment Successful")
    print("Remaining Balance:", balance)
else:
    print("Insufficient Balance")
