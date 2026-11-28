
class Vozidlo:
    def __init__(self, znacka, farba, typ_paliva, palivo):
        self.znacka = znacka
        self.farba = farba
        self.typ_paliva = typ_paliva
        self.palivo = palivo

    def jazdi(self):
        if self.palivo >= 5:
            self.palivo -= 5
            print(self.znacka, "jazdi. Spotrebovalo 5 jednotiek paliva.")
        else:
            print("Nedostatok paliva!")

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

    def otvor_kufor(self):
        print(self.znacka, "- kufor je otvoreny.")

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

class ElektrickeAuto(Auto):
    def __init__(self, znacka, farba, kapacita_baterie, pocet_dveri):
        super().__init__(znacka, farba, "elektrina", kapacita_baterie, pocet_dveri)

    def jazdi(self):
        if self.palivo >= 10:
            self.palivo -= 10
            print(self.znacka, "jazdi na elektrinu.")
        else:
            print("Bateria je vybita!")

    def natankuj(self, mnozstvo):
        self.palivo += mnozstvo
        print("Bateria nabita o", mnozstvo, "kWh")

    def eco_rezim(self):
        print("Zapnuty ECO rezim - setrenie energie!")

class BenzinoveAuto(Auto):
    def __init__(self, znacka, farba, palivo, pocet_dveri, oktanove_cislo):
        super().__init__(znacka, farba, "benzin", palivo, pocet_dveri)
        self.oktanove_cislo = oktanove_cislo

    def sportovy_rezim(self):
        print("Zapnuty sportovy rezim!")

class NaftoveAuto(Auto):
    def __init__(self, znacka, farba, palivo, pocet_dveri):
        super().__init__(znacka, farba, "nafta", palivo, pocet_dveri)
        self.adblue = True

    def kontrola_adblue(self):
        print("AdBlue:", "dostatok" if self.adblue else "nedostatok")



print("----- OBYCAJNE AUTO -----")

auto1 = Auto("BMW", "cierna", "benzin", 50, 4)
auto1.vypis_info()
auto1.jazdi()
auto1.vypis_info()
auto1.natankuj(20)
auto1.vypis_info()
auto1.otvor_kufor()


print("\n----- DODAVKA -----")

dodavka1 = Dodavka("Ford", "biela", "nafta", 80, 1500)
dodavka1.naloz_tovar(500)
dodavka1.naloz_tovar(300)
print("Aktualny naklad:", dodavka1.naklad, "kg")
dodavka1.vyloz_tovar()
print("Aktualny naklad:", dodavka1.naklad, "kg")
dodavka1.jazdi()


print("\n----- ELEKTRICKE AUTO -----")

elektro1 = ElektrickeAuto("Tesla", "cervena", 80, 4)
elektro1.vypis_info()
elektro1.jazdi()
elektro1.vypis_info()
elektro1.natankuj(30)
elektro1.eco_rezim()


print("\n----- BENZINOVE AUTO -----")

benzin1 = BenzinoveAuto("Audi", "modra", 60, 4, 98)
benzin1.vypis_info()
benzin1.jazdi()
benzin1.sportovy_rezim()
print("Oktanove cislo:", benzin1.oktanove_cislo)


print("\n----- NAFTOVE AUTO -----")

nafta1 = NaftoveAuto("Volkswagen", "siva", 70, 5)
nafta1.vypis_info()
nafta1.jazdi()
nafta1.kontrola_adblue()
