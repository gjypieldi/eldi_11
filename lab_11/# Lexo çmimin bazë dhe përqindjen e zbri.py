# Lexo çmimin bazë dhe përqindjen e zbritjes
baze = float(input("Cmimi bazë: "))
zb = float(input("Zbritja (%): "))

# Kontrollo për validitetin e inputeve
if baze < 0 or zb < 0 or zb > 100:
    print("Gabim: Çmimi dhe zbritja duhet të jenë pozitive dhe zbritja të jetë në intervalin [0, 100].")
else:
    # Llogarit pas zbritjes
    pas = baze * (1 - zb / 100)
    # Llogarit çmimin final pas shtimit të TVSH
    final = pas * 1.15

    # Shfaq rezultatet me dy shifra
    print(f"Pas zbritjes: {pas:.2f}")
    print(f"Me TVSH (15%): {final:.2f}")
