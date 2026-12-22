guests = 0
name = input("Guest Name (done to finish): ")

while name != "done":
    guests = guests + 1
    print(f"Welcome {name}")
    name = input("Guest Name (done to finish): ")

print(f"Checked in: {guests}")
