i = 1
while i <= 5:
    print(1)
    i += 1

# Cvičení 1 - Opakované výpisy ("ahoj")
pocet = 1
    print(f"{pocet}ahoj!")    
    pocet += 1

#odpočítávání 10 - 1 a poté vypiš start 
pocet = 10
print(f"Odpočet: {pocet}")
pocet -= 1
while pocet > 0:
    print(pocet)
    pocet -= 1
print("start")       

#Vytvoř program, který se tě zeptá na heslo, pokud heslo zadáš "dvořák", tak se vypíše "gratuluji". V opačném případě vypíše "špatně", a bude se smyčka opakovat.
heslo = input("Zadejte heslo:") 
while heslo != "Dvorak":
    print("Špatně")
    heslo = input("Zadejte heslo:") 
print("Gratuluji!")    

#menu aplikace

print("Vítejte v aplikaci")
print("===============menu==============")
print("1) Start hry")
print("2) Konec")
while True:
    volba = input("Zadejte jednu z možností:")
    if volba == "1":
        while True:
            print("1. lokace hry")
            input()
            volba == input()
            if volba == "1":
                exit()
    elif volba == "2":
        exit()    