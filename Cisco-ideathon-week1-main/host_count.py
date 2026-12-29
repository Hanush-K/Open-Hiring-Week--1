prefix = int(input("Enter subnet prefix (8 to 30): "))

if 8 <= prefix <= 30:
    total = 2 ** (32 - prefix)
    print("Total addresses:", total)
    print("Usable hosts:", total - 2)
else:
    print("Enter a prefix from 8 to 30")
