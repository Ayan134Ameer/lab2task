employees = [
    ("E101", "Ali", "IT", 85000),
    ("E102", "Sara", "HR", 75000),
    ("E103", "Ahmed", "IT", 95000),
    ("E104", "Zain", "Finance", 90000)
]

idstuff = {}

for x in employees:
    idstuff[x[0]] = x


IT_people = []

for x in employees:
    if x[2] == "IT":
        IT_people.append(x)


total = 0

for x in employees:
    total = total + x[3]

average = total / len(employees)


Rich_people = employees[0]

for x in employees:
    if x[3] > Rich_people[3]:
        Rich_people = x


departments = set()

for x in employees:
    departments.add(x[2])


deptcount = {}

for x in employees:
    if x[2] in deptcount:
        deptcount[x[2]] += 1
    else:
        deptcount[x[2]] = 1


print("IT employees:")

for x in IT_people:
    print(x)


print("\nAverage salary:", average)

print("\nHighest salary:", Rich_people)

print("\nDepartments:", departments)

print("\nDepartment counts:", deptcount)


print("\nEmployee E103:", idstuff["E103"])