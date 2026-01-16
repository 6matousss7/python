print("Vítejte v mé textové adventuře: ")
hrac = input("Zadejte jméno:")
print(f"Hráč: {hrac}. Vítejte ve hře.")
while True:


    print("jsi v lese. kam se vydáš?")
    print("1) Sever")
    print("2) Jih")
    print("3) Východ")
    print("4) Západ")


    volba = input("Zadejte jednu z možností: ")
    if volba == "1":
        while True:
            print("Našel jsi svoji mrtvou mámu.")
            print("Co uděláš?")
            print("1) Pohřbíš ji.")
            print("2) kopneš do ní a jdeš dál.")
            volba == input("Zadejte jednu z možností: ")
            if volba == "1":
                print("Osvobodil jsi její duši, pomůže ti se dostat z ostrova. Můžeš jet domů.")
                input("Por návrat na začátek stiskni Enter!")
                break
            elif volba == "2":
                print("Jsi nevychovaný zmetek, tvá duše je odsouzena k zatracení!!!") 
                input("Por návrat na začátek stiskni Enter!")
                break    
    elif volba == "2":
        while True:
            print("Jdeš stále dál, ale nic jsi nenašel, jen tě bolí nohy.")
            print("Co budeš dělat dál?")
            print("1) Budeš čekat na pomalou smrt.")
            print("2) Půjdeš ještě dál a budeš doufat.")
            volba == input("Zadejte jednu z možností: ")
            if volba == "1":
                print("Po mnoha hodínách ses dočkal, padla tma a sežralo tě nějaké divoké zvíře. YU DIED.")
                input("Por návrat na začátek stiskni Enter!")
                break
            elif volba == "2":
                print("Nemusel ses ani snažit, za chvíli si padnul vyčerpáním a vzbudil ses v moment, kdy tě žralo nějaké divoké zvíře. YU DIED.")  
                input("Por návrat na začátek stiskni Enter!")
                break  
    elif volba == "3":
        while True:
            print("Našel jsi svého mrtvého tátu.")
            print("Co uděláš?")
            print("1) Pohřbíš ho.")
            print("2) kopneš do něj a jdeš dál.")
            if volba == "1":
                print("Osvobodil jsi jeho duši, pomůže ti se dostat z ostrova. Můžeš jet domů.")
                input("Por návrat na začátek stiskni Enter!")
                break
            elif volba == "2":
                print("Jsi nevychovaný zmetek, tvá duše je odsouzena k zatracení!!!")
                input("Por návrat na začátek stiskni Enter!")
                break
    elif volba == "4":
        while True:
            print("Našel jsi loď.")
            print("Co uděláš?")
            print("1) Nastoupíš do ní.")
            print("2) Zůstaneš na ostrově, protože si myslíš že je to nějaká bouda.")
            volba == input("Vyber jednu z možností: ")
            if volba == "1":
                print("Takhle jednoduché to být nemohlo. Nastoupil jsi do lodi a vyplul na moře. Až na širém moři sis všiml že je v lodi díra. Loď se potopila a utopil ses.")
                input("Por návrat na začátek stiskni Enter!")
                break
            elif volba == "2":
                print("Nenastoupil jsi a čekal na pláži, jetli nepřijede pomoc. Žádná nepřijela") 
                input("Por návrat na začátek stiskni Enter!")
                break   
        
input("Pro ukončení hry zmáčknětě enter.")

while True:
    print("Toto je nekonečný cyklus")
    volba = input("Zadjte jednu z možností")
    if volba == "1":
        print("Zadal jsi volbu 1")
    else:
        break    

input()