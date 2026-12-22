nights = int(input("Nights (1-14): "))

while nights < 1 or nights > 14:
    print("Invalid input. Please enter 1 to 14.")
    nights = int(input("Night (1-14): "))

print(f"Booked for {nights} nights. Welcome!")