transactions = [
    "T101", "T102", "T103", "T101",
    "T104", "T102", "T105", "T103",
    "T106", "T101"
]

seen = set()
dupes = set()

for x in transactions:
    if x in seen:
        dupes.add(x)
    else:
        seen.add(x)


print("Duplicate transactions:", dupes)
print("Unique transactions:", seen)