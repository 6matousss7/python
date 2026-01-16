import random
 
kamen = "kámen"
 
papir = "papír"
 
nuzky = "nůžky"
while True:
 
    game_assetes = [kamen, nuzky, papir, exit]
    pc_choice = random.randint(0,3)
 
    uziv_volba = int(input("0 = kámen, 1 = nůžky, 2 = papír"))
    if uziv_volba < 0 or uziv_volba > 2:
        print("špatně, prohráváš")
    else:
        print("Tvoje volba:")
        print(game_assetes[uziv_volba])
        print("volba Pc:")
        print(game_assetes[pc_choice])
 
       
        if uziv_volba == pc_choice:
            print("remíza")
            celkem += 1
        elif uziv_volba == 0 and pc_choice == 2:
            print("PROHRA")
            prohra += 1
            celkem += 1
        elif uziv_volba == 0 and pc_choice == 1:
            print("VÝHRA")
            vyhra += 1
            celkem += 1
        elif uziv_volba == 1 and pc_choice == 0:
            print("PROHRA")
            prohra += 1
            celkem += 1
        elif uziv_volba == 1 and pc_choice == 2:
            print("VÝHRA")
            vyhra += 1
            celkem += 1
        elif uziv_volba == 2 and pc_choice == 0:
            print("VÝHRA")
            vyhra += 1
            celkem += 1
        elif uziv_volba == 2 and pc_choice == 1:
            print("PROHRA")
            prohra += 1
            celkem += 1
        else:
            print("PROHRA")
            prohra += 1
            celkem += 1
    print(f"Výhry: {vyhra}, Prohry: {prohra}, Celkem: {celkem}")
    volba = input()
    if uziv_volba == 3:
            print("Exit")
            exit()
 
 