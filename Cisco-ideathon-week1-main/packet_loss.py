sent = int(input("Packets sent: "))
received = int(input("Packets received: "))

if sent > 0 and 0 <= received <= sent:
    lost = sent - received
    percentage = lost * 100 / sent
    print("Packets lost:", lost)
    print(f"Packet loss: {percentage:.2f}%")
else:
    print("Invalid packet counts")
