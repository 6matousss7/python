u = float(input("účet brz spropitného"))
p = float(input("spropitné v procentech"))
o = float(input("počet osob"))
sprop = u * (p /100)
celkem = u + sprop
podíl = celkem / o
print(f"každý zaplatí: {podíl:.2f}kč")
print(f"celkem:{celkem:.2f}kč")

