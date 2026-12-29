n = int(input("Number of devices: "))
addresses = []

for i in range(n):
    ip = input("Enter IP address: ").strip()
    if ip in addresses:
        print("Duplicate IP:", ip)
    else:
        addresses.append(ip)
        print("IP added")

print("Unique IP addresses:", len(addresses))
