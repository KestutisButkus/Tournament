MIN_CAT = 1
MAX_CAT = 10
MIN_M = 5
MAX_M = 20
GAMES = 5

m = int(input())

if not (MIN_M <= m <= MAX_M):
    raise SystemExit

points = {i: 0 for i in range(MIN_CAT, MAX_CAT + 1)}

for _ in range(m):
    data = list(map(int, input().split()))

    category = data[0]

    if MIN_CAT <= category <= MAX_CAT:
        points[category] += sum(data[1 : GAMES + 1])

for category in range(MIN_CAT, MAX_CAT + 1):
    print(category, points[category])
    
    
# ---------------------- Papildoma užduotis ----------------------

used = {k: v for k, v in points.items() if v > 0}

if used:
    max_score = max(used.values())
    min_score = min(used.values())

    max_cat = [k for k, v in used.items() if v == max_score]
    min_cat = [k for k, v in used.items() if v == min_score]

    max_cat_str = ", ".join(map(str, max_cat))
    min_cat_str = ", ".join(map(str, min_cat))

    print(f"Daugiausiai: {max_cat_str}: {max_score}")
    print(f"Mažiausiai: {min_cat_str}: {min_score}")
    
# ----------------------------------------------------------------
