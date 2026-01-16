a = int(input("zadej první číslo:"))
b = int(input("zadej druhé číslo"))
op = input("zadej operátor")

if op =="+":
    vysledek = a + b
elif op == "-":
    vysledek = a - b
elif op == "*":
    vysledek = a * b
elif op == "/":
    vysledek = a / b
print("výsledek je: ", vysledek)
