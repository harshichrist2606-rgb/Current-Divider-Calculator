print("Current Divider Calculator")

it = float(input("Enter total current (A): "))
r1 = float(input("Enter R1 resistance (ohms): "))
r2 = float(input("Enter R2 resistance (ohms): "))

if it < 0:
    print("Current cannot be negative.")
elif r1 <= 0 or r2 <= 0:
    print("Resistance must be greater than zero.")
else:
    i1 = it * r2 / (r1 + r2)
    i2 = it * r1 / (r1 + r2)

    print(f"Current through R1 = {i1:.2f} A")
    print(f"Current through R2 = {i2:.2f} A")
