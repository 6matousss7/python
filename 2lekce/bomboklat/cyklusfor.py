
#For cyklus
for cislo in range(5):
    print(f"Číslo: {cislo}")

#Pole
ovoce = ["Jablko", "Hruška", "Pomeranč"]
print(ovoce)
print(ovoce[1])

#For cyklus a pole
for kus in ovoce:
    print(f"Mám rád: {kus}")

# N-tice
student = ("Anna", 17)  
print(student[0])
print(student[1])

#Pole a N-tice
studenti = [("Anna", 17), ("Jan", 16), ("Eliška", 18)]
for jmeno, vek in studenti:
    print(f"Jméno: {jmeno}, Věk: {vek}")
    