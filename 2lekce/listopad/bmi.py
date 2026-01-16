výška = float(input("zadej výšku"))
vaha = float(input("zadej hmotnost"))
bmi = vaha / (výška ** 2)
print(f"tvoje bmi je: {bmi:.2f}")
if bmi < 18.5:
    print("podváha")
elif 18.5 <= bmi <= 24.9:
    print("normální váha")
elif 25 <= bmi <= 29.9:
    print("nadváha")
elif 30 <= bmi <= 34.9:
    print("obezita 1. stupně")
elif 35 <= bmi <=39.9:
    print("obezita 2. stupně")
else:
    print("obezita 3. stupně")