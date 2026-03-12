def ucitaj_zadatke(dat):
    zadaci = []
    with open(dat, "r") as f:
        for red in f:
            zadaci.append(red.strip())
        return zadaci

def dodaj_zadatak(zadaci):
    novi = input("Koji zadatak želiš unesti? ")
    zadaci.append(novi.strip())

    def prikazi_zadatke(zadaci):
        i = 1
        for a in zadaci:
            print(f"{i}.ti {a}")
            i+=1
    zadaci = ucitaj_zadatke("todo.txt")
    print("Novi zadatak je uspješno dodan.")
while True:
    print("1. Pokaži zadatke.")
    print("2. Dodaj zadatak")
    print("3. Obriši zadatak")
    print("4. Izlaz")
    izbor = int(input("Odaberi opciju:"))

    if izbor == 1:
        prikazi_zadatak