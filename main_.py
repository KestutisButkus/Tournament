MIN_CAT = 1          # Mažiausias leistinas kategorijos numeris
MAX_CAT = 10         # Didžiausias leistinas kategorijos numeris
MIN_M = 5            # Mažiausias leistinas dalyvių skaičius
MAX_M = 20           # Didžiausias leistinas dalyvių skaičius
GAMES = 5            # Kiek žaidimų rezultatų skaitoma iš eilutės

m = int(input())     # Įvedamas dalyvių skaičius, konvertuojamas į int

if not (MIN_M <= m <= MAX_M):   # Tikrinama, ar m patenka į leistiną intervalą
    raise SystemExit            # Jei ne – programa baigiama be klaidos pranešimo

points = {i: 0 for i in range(MIN_CAT, MAX_CAT + 1)}  # Žodynas {1:0, 2:0, ..., 10:0}

for _ in range(m):                              # Ciklas kartojamas m kartų
    data = list(map(int, input().split()))      # Eilutė skaitoma, išdalijama tarpais, konvertuojama į int sąrašą

    category = data[0]                          # Pirmas skaičius – kategorijos numeris

    if MIN_CAT <= category <= MAX_CAT:          # Tikrinama, ar kategorija galiojanti (1–10)
        points[category] += sum(data[1:GAMES + 1])  # Žaidimų taškai (pozicijos 1–5) susumuojami ir pridedami

for category in range(MIN_CAT, MAX_CAT + 1):   # Einama per visas 10 kategorijų
    print(category, points[category])           # Spausdinama kategorija ir jos taškų suma

used = {
    k: v for k, v in points.items() if v > 0   # Filtruojamos tik kategorijos, gavusios > 0 taškų
}

if used:                                        # Jei bent viena kategorija turi taškų
    max_score = max(used.values())              # Randama didžiausia taškų reikšmė
    min_score = min(used.values())              # Randama mažiausia taškų reikšmė

    max_cat = [k for k, v in used.items() if v == max_score]   # Surenkamos VISOS kategorijos su max taškai
    min_cat = [k for k, v in used.items() if v == min_score]   # Surenkamos VISOS kategorijos su min taškais

    max_cat_str = ", ".join(map(str, max_cat))  # Kategorijų numeriai sujungiami į tekstą per kablelį
    min_cat_str = ", ".join(map(str, min_cat))  # analogiškai min kategorijoms

    print(f"Daugiausiai: {max_cat_str}: {max_score}")   # Spausdinamas max rezultatas
    print(f"Mažiausiai: {min_cat_str}: {min_score}")    # Spausdinamas min rezultatas