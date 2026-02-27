# prompt user for input in kg
mass = float(input("What is your mass in kg? "))

c = 300_000_000

energy = mass * c**2

#print(int(energy)) or
print(f"{energy:.0f}")
