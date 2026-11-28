
import time

class Vozidlo:
    def __init__(self, znacka, farba, typ_paliva, palivo):
        self.znacka = znacka
        self.farba = farba
        self.typ_paliva = typ_paliva
        self.palivo = palivo

    def jazdi(self):
        if self.palivo >= 5:
            self.palivo -= 5
            print("Jazdim..")
            time.sleep(2)
            print("Spotrebovalo sa 5 jednotiek paliva.")
            print("Zostavajuce palivo:", self.palivo)
        else:
            print("Nemas dostatok paliva! Najprv musis natankovat.")

    def natankuj(self, mnozstvo):
        self.palivo += mnozstvo
        print("Natankovane:", mnozstvo)

    def vypis_info(self):
        print("Znacka:", self.znacka)
        print("Farba:", self.farba)
        print("Typ paliva:", self.typ_paliva)
        print("Palivo:", self.palivo)


class Auto(Vozidlo):
    def __init__(self, znacka, farba, typ_paliva, palivo, pocet_dveri):
        super().__init__(znacka, farba, typ_paliva, palivo)
        self.pocet_dveri = pocet_dveri


class Dodavka(Vozidlo):
    def __init__(self, znacka, farba, typ_paliva, palivo, nosnost):
        super().__init__(znacka, farba, typ_paliva, palivo)
        self.nosnost = nosnost
        self.naklad = 0

    def naloz_tovar(self, hmotnost):
        if self.naklad + hmotnost <= self.nosnost:
            self.naklad += hmotnost
            print("Tovar nalozeny:", hmotnost, "kg")
        else:
            print("Dodavka je pretazena!")

    def vyloz_tovar(self):
        self.naklad = 0
        print("Vsetok tovar bol vylozeny.")


class Elektricke_auto(Auto):
    def __init__(self, znacka, farba, typ_paliva, palivo, pocet_dveri, kapacita_baterie):
        super().__init__(znacka, farba, "Elektrina", palivo, pocet_dveri)
        self.kapacita_baterie = kapacita_baterie

    def jazdi(self):
        if self.palivo >= 10:
            self.palivo -= 10
            print(self.znacka, "jazdi na elektrinu.")
            print("Zostavajuca bateria:", self.palivo, "kWh")
        else:
            print("Bateria je vybita! Najprv musis nabit auto.")

    def natankuj(self, mnozstvo):
        if self.palivo + mnozstvo <= self.kapacita_baterie:
            self.palivo += mnozstvo
            print("Bateria nabita o", mnozstvo, "kWh")
        else:
            print("Prekrocil si maximalnu kapacitu baterie!")

    def eco_rezim(self):
        print("Zapnuty ECO rezim - setrenie energie!")


class Benzinove_auto(Auto):
    def __init__(self, znacka, farba, typ_paliva, palivo, pocet_dveri):
        super().__init__(znacka, farba, "Benzin", palivo, pocet_dveri)

    def sportovy_rezim(self):
        print("Zapnuty sportovy rezim!")


class NaftoveAuto(Auto):
    def __init__(self, znacka, farba, palivo, pocet_dveri):
        super().__init__(znacka, farba, "Nafta", palivo, pocet_dveri)
        self.adblue = True

    def kontrola_adblue(self):
        print("AdBlue:", "dostatok" if self.adblue else "nedostatok")


print("===== VYBER VOZIDLA =====")
print("1 - Auto")
print("2 - Dodavka")
print("3 - Elektricke auto")
print("4 - Benzinove auto")
print("5 - Naftove auto")

while True:
    vyber = input("Vyber vozidlo (1-5): ")

    if vyber in ["1", "2", "3", "4", "5"]:
        break
    else:
        print("Neplatny vyber! Skus znova.")


znacky = ["BMW", "Audi", "Ford", "Mercedes", "Tesla", "Volkswagen", "Toyota"]

while True:
    print("Dostupne znacky:", ", ".join(znacky))
    znacka = input("Vyber znacku zo zoznamu: ")

    if znacka in znacky:
        break
    else:
        print("Tato znacka nie je v ponuke! Skus znova.")


farby = ["cierna", "biela", "cervena", "modra", "siva"]

while True:
    print("Dostupne farby:", ", ".join(farby))
    farba = input("Vyber farbu zo zoznamu: ").lower()

    if farba in farby:
        break
    else:
        print("Tato farba nie je v ponuke! Skus znova.")


if vyber == "1":
    while True:
        typ = input("Vyber palivo (benzin/nafta): ").lower()
        if typ in ["benzin", "nafta"]:
            break
        print("Neplatny typ paliva! Skus znova.")

    while True:
        try:
            palivo = int(input("Zadaj aktualne mnozstvo paliva v litroch: "))
            if palivo >= 0:
                break
            print("Mnozstvo nemoze byt zaporne!")
        except ValueError:
            print("Zadaj cele cislo!")

    while True:
        try:
            dvere = int(input("Zadaj pocet dveri (2/4/5): "))
            if dvere in [2, 4, 5]:
                break
            print("Neplatny pocet dveri!")
        except ValueError:
            print("Zadaj cele cislo!")

    vozidlo = Auto(znacka, farba, typ, palivo, dvere)


elif vyber == "2":
    while True:
        typ = input("Vyber palivo (benzin/nafta): ").lower()
        if typ in ["benzin", "nafta"]:
            break
        print("Neplatny typ paliva! Skus znova.")

    while True:
        try:
            palivo = int(input("Zadaj aktualne mnozstvo paliva v litroch: "))
            if palivo >= 0:
                break
            print("Mnozstvo nemoze byt zaporne!")
        except ValueError:
            print("Zadaj cele cislo!")

    while True:
        try:
            nosnost = int(input("Zadaj maximalnu nosnost dodavky v kg: "))
            if nosnost > 0:
                break
            print("Nosnost musi byt vacsia ako 0!")
        except ValueError:
            print("Zadaj cele cislo!")

    vozidlo = Dodavka(znacka, farba, typ, palivo, nosnost)


elif vyber == "3":
    znacky_elektro = ["Tesla", "BMW", "Audi", "Volkswagen"]

    while znacka not in znacky_elektro:
        print("Tato znacka nie je v ponuke elektrickych aut!")
        print("Dostupne znacky:", ", ".join(znacky_elektro))
        znacka = input("Vyber znacku zo zoznamu: ")

    while True:
        try:
            kapacita = int(input("Zadaj maximalnu kapacitu baterie v kWh: "))
            if kapacita > 0:
                break
            print("Kapacita musi byt vacsia ako 0!")
        except ValueError:
            print("Zadaj cele cislo!")

    while True:
        try:
            palivo = int(input("Zadaj aktualne nabitie baterie v kWh: "))
            if 0 <= palivo <= kapacita:
                break
            print("Nabitie musi byt medzi 0 a", kapacita)
        except ValueError:
            print("Zadaj cele cislo!")

    while True:
        try:
            dvere = int(input("Zadaj pocet dveri (2/4/5): "))
            if dvere in [2, 4, 5]:
                break
            print("Neplatny pocet dveri!")
        except ValueError:
            print("Zadaj cele cislo!")

    vozidlo = Elektricke_auto(znacka, farba, "Elektrina", palivo, dvere, kapacita)


elif vyber == "4":
    while True:
        try:
            palivo = int(input("Zadaj aktualne mnozstvo benzinu v litroch: "))
            if palivo >= 0:
                break
            print("Mnozstvo nemoze byt zaporne!")
        except ValueError:
            print("Zadaj cele cislo!")

    while True:
        try:
            dvere = int(input("Zadaj pocet dveri (2/4/5): "))
            if dvere in [2, 4, 5]:
                break
            print("Neplatny pocet dveri!")
        except ValueError:
            print("Zadaj cele cislo!")

    vozidlo = Benzinove_auto(znacka, farba, "Benzin", palivo, dvere)


elif vyber == "5":
    while True:
        try:
            palivo = int(input("Zadaj aktualne mnozstvo nafty v litroch: "))
            if palivo >= 0:
                break
            print("Mnozstvo nemoze byt zaporne!")
        except ValueError:
            print("Zadaj cele cislo!")

    while True:
        try:
            dvere = int(input("Zadaj pocet dveri (2/4/5): "))
            if dvere in [2, 4, 5]:
                break
            print("Neplatny pocet dveri!")
        except ValueError:
            print("Zadaj cele cislo!")

    vozidlo = NaftoveAuto(znacka, farba, palivo, dvere)


while True:
    print("\n===== MENU =====")
    print("1 - Zobrazit informacie o vozidle")
    print("2 - Jazdit")
    print("3 - Natankovat alebo nabit bateriu")
    print("4 - Specialne funkcie vozidla")
    print("5 - Ukoncit program")

    akcia = input("Vyber akciu (1-5): ")

    if akcia == "1":
        vozidlo.vypis_info()

    elif akcia == "2":
        vozidlo.jazdi()

    elif akcia == "3":
        while True:
            try:
                mnozstvo = int(input("Kolko litrov alebo kWh chces doplnit? "))
                if mnozstvo > 0:
                    break
                print("Zadaj kladne mnozstvo!")
            except ValueError:
                print("Zadaj cele cislo!")

        vozidlo.natankuj(mnozstvo)

    elif akcia == "4":
        if isinstance(vozidlo, Dodavka):
            print("1 - Nalozit tovar")
            print("2 - Vylozit tovar")
            moznost = input("Vyber akciu (1/2): ")

            if moznost == "1":
                while True:
                    try:
                        hmotnost = int(input("Zadaj hmotnost tovaru v kg: "))
                        if hmotnost > 0:
                            break
                        print("Zadaj kladnu hmotnost!")
                    except ValueError:
                        print("Zadaj cele cislo!")

                vozidlo.naloz_tovar(hmotnost)

            elif moznost == "2":
                vozidlo.vyloz_tovar()

            else:
                print("Neplatna moznost!")

        elif isinstance(vozidlo, Elektricke_auto):
            vozidlo.eco_rezim()

        elif isinstance(vozidlo, Benzinove_auto):
            vozidlo.sportovy_rezim()

        elif isinstance(vozidlo, NaftoveAuto):
            vozidlo.kontrola_adblue()

        else:
            print("Toto vozidlo nema specialne funkcie.")

    elif akcia == "5":
        print("Koniec programu.")
        break

    else:
        print("Neplatna moznost!")
