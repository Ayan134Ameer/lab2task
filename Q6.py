logs = [
    "INFO", "ERROR", "WARNING",
    "INFO", "ERROR", "INFO",
    "WARNING", "INFO", "ERROR"
]

counts = {}

for x in logs:
    if x in counts:
        counts[x] += 1
    else:
        counts[x] = 1


print("Log counts:")

for j in counts:
    print(j, "=", counts[j])

print("\nLog types:", counts.keys())

most = ""
big = 0

for k in counts:
    if counts[k] > big:
        big = counts[k]
        most = k


print("Most frequent:", most)