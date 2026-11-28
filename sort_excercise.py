cisla = input("Napis cisla ktore chces zoradit s medzerou: ")
cisla = [int(x) for x in cisla.split()]

def najmensie():
 for i in range(len(cisla)):
    for j in range(len(cisla) - i - 1):
        if cisla[j] > cisla[j + 1]:
            cisla[j], cisla[j + 1] = cisla[j + 1], cisla[j]

 print("Zoradene cisla od najmensieho po najvaci:", cisla)

def najvacie():
 for i in range(len(cisla)):
   for j in range(len(cisla) - i - 1):
     if cisla[j] < cisla[j + 1]:
            cisla[j], cisla[j + 1] = cisla[j + 1], cisla[j]
 print("zoradene cisla od najvacieho po najmensie:", cisla)

while True:
 styl_zoradenia = input("od najmensieho po najvaci napis 1/2 alebo ked chces este nieco pridat tak napis p: ")

 if styl_zoradenia.lower() == "1":
   najmensie()
 elif styl_zoradenia.lower() == "2":
   najvacie()
 elif styl_zoradenia.lower() == "p":


    nove_cisla = input("Co chces este pridat s medzerami: ")
    nove_cisla = [int(x) for x in nove_cisla.split()]

    cisla = nove_cisla + cisla
    continue
 
 else:
    break