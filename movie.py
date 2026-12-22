# week 03 - demo movie ticket prices

age = int(input("Age: "))
matinee = input("Matinee (yes/no): ")

if age < 12:
    price = 8.00
    print("Child discount")
elif age >= 65:
    price = 9.00
    print("Senior discount")
else:
    price = 12.00

if matinee == "yes" and age >= 65:
    price = 5.00
print(f"Ticket price: ${price:.2f}")