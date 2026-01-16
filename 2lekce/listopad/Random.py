import random
import mujmodul
 
cislo = random.randint(1,10)
print(cislo)
print(mujmodul.moje_cislo)
 
hod_kostky = random.randint(0,6)
print(f"hod kostky: {hod_kostky}")
 
ovoce = ["Jablko", "Hruška", "Banán"]
ovoce[1] = "Nektarinka"
ovoce.append("Meruňka")
print(ovoce[-1])
print(ovoce[0])
print(ovoce[1])
print(random.choice(ovoce))
 
kamarad = ["Anina", "Matouš", "Saša", "Denis", "Jáchym", "Tadeáš"]
kamaradi = random.choice(kamarad)
print(f"Kdo platí? {kamaradi}")
 
ovoce = ["Jahody", "Nektarinky"]
zelenina = ["špenát", "Kedlubna"]
vnoreny_seznam = [ovoce, zelenina]
print(vnoreny_seznam[0][1])
print(vnoreny_seznam[1][1])