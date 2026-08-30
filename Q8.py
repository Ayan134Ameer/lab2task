emails = [
    "ali@gmail.com", "sara@yahoo.com",
    "ali@gmail.com", "ahmed@gmail.com",
    "sara@yahoo.com", "zain@hotmail.com"
]

unique = []
seen = set()

for x in emails:
    if x not in seen:
        unique.append(x)
        seen.add(x)


print(unique)