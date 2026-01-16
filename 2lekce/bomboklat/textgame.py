print("Vítejte v mé hře")
jmeno = input("zadej jméno")
print(f"Hráč: {jmeno}. Vítej ve hře")
print("jsi na žižkově. kam se vydáš?")
print("1:na gmhs")
print("2: na žižkovskou věž")
print("3: k havlíčkovy")
x = input("zadej možnost 1-3: ")
if x == "1":
    print("potkal jsi Hubáčkovou a ta tě proklela")
elif x == "2":
    print("spadl jsi a umřel")
elif x == "3":
    print("potkal jsi Jirku a získal jsi pivo")
    print("Co uděláš?")
    print("1: vypiješ ho u havlíčka")
    print("2: dojedeš s nim k churchilovy a dáš si ho tam")
    y = input("zadej jednu možnost")
    if y == "1":
        print("potkal jsi místní obyvatele a sebrali ti pivo")
        print("1: dojdeš jsi pro další")
        print("2: pojedeš radši domu")
        z = input("zadej jednu možnost: ")
        if z == "1":
            print("teď už ti ho nesebrali a jsi spokojený:)")
        elif z == "2":
            print("jsi v bezpečí ale smutný :(")

    elif y == "2":
        print("vychutnal jsi si pivo a máš dobrou náladu")
input("pro ukončení zadejte enter")
