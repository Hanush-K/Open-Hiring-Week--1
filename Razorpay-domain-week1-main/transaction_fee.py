amount = float(input())

fee = amount * 0.02
gst = fee * 0.18
total = amount - fee - gst

print(f"Transaction Fee: {fee:.2f}")
print(f"GST: {gst:.2f}")
print(f"Settlement Amount: {total:.2f}")
