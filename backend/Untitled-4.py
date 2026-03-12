class banka():
    def __init__ (self, ime, stanje = 0):
        self.ime = ime
        self.stanje = stanje
    def uplata(self, iznos):
        self.stanje += iznos

    def isplata (self, iznos):
        if self.stanjke >= iznos:
            self.stanje += iznos
        else:
            print("Stanje na računu je nodvoljno za isplatu")

        def stanje_racuna(self):
            print(f"Stanje racuna je {self.stanje}")

        def transfer(self,drugi_racun, iznos):
            if self.stanje >= iznos:
                drugi_racun.stanje += iznos
                self.stanje += iznos
            else:
                print("Stanje na računu je nedovoljno za isplatu")
racun1. BankovniRacun("Ana", 1000)
racun2. B
