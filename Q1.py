students = {
    "Ali": [78, 85, 90, 88],
    "Sara": [92, 95, 89, 94],
    "Ahmed": [70, 75, 72, 68],
    "Zain": [85, 80, 87, 90]
}

threshold = 80

highest = ""
highmark = 0

for stu in students:
    avg = sum(students[stu]) / len(students[stu])
    print(stu, "average =", avg)

    if avg > highmark:
        highmark = avg
        highest = stu


print("Highest performing student:", highest,"\n")
print("Average:", highmark,"\n")

print("Students above threshold: \n")

for s in students:
    avg = sum(students[s]) / len(students[s])

    if avg > threshold:
        print(s)