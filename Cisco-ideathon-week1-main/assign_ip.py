n = int(input("Number of lab computers: "))

if 1 <= n <= 253:
    print("Gateway: 192.168.10.1")
    for i in range(1, n + 1):
        print("PC", i, "IP:", "192.168.10." + str(i + 1))
else:
    print("Enter a number from 1 to 253")
