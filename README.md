# Kategorijų taškų skaičiavimo programa

Konsolės programa, skirta suskaičiuoti dalyvių taškus pagal kategorijas
ir nustatyti geriausią bei silpniausią kategoriją.

## Reikalavimai

- Python 3.6 ir naujesnė versija (f-eilutėms)
- Nereikalingi jokie papildomi paketai

## Paleidimas

```
python score.py
```

Arba su failu:

```
python score.py < duomenys.txt
```

## Įvesties formatas

Pirmoje eilutėje — dalyvių skaičius `m` (5 ≤ m ≤ 20).
Kiekvienoje iš `m` eilučių — kategorijos numeris (1–10) ir
iki 5 žaidimų taškų, atskirti tarpais:

```
6
3 10 20 15 5 8
1 5 5 5 5 5
...
```

## Išvestis

Kiekvienos kategorijos (1–10) sumos, po jų — daugiausiai
ir mažiausiai taškų surinkusios kategorijos.

## Konstantos (score.py)

| Konstanta | Reikšmė | Paskirtis            |
|-----------|---------|----------------------|
| MIN_CAT   | 1       | Min. kategorija      |
| MAX_CAT   | 10      | Max. kategorija      |
| MIN_M     | 5       | Min. dalyvių sk.     |
| MAX_M     | 20      | Max. dalyvių sk.     |
| GAMES     | 5       | Žaidimų skaičius     |

## Ribojimai

- Jei `m` nepatenka į [5, 20], programa baigia darbą be klaidos.
- Negaliojantys kategorijų numeriai tyliai ignoruojami.
- Jei nė viena kategorija nesurinkų taškų, max/min eilutės
  nespausdinamos.

## Licencija

MIT
