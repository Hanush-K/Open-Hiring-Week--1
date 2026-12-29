print("1 = Lab, 2 = Office")
source = int(input("Source room: "))
destination = int(input("Destination room: "))

if source not in [1, 2] or destination not in [1, 2]:
    print("Invalid room")
elif source == destination:
    print("Allowed through the switch")
elif source == 1:
    print("Lab to office blocked")
else:
    print("Office to lab allowed through the router")
