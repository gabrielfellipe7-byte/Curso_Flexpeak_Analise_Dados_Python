nomes = ["bianca","adrine", "lucas", "enzo", "bianca", "gerson","bianca"]
print (nomes)

for nome in nomes [:]:
    if nome == "bianca":
        nomes.remove(nome)
        print(nomes)
    