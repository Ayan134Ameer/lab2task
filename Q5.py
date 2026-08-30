employees = {
    "E101": ["Ali", "IT", 85000, "Developer"],
    "E102": ["Sara", "HR", 75000, "Manager"],
    "E103": ["Ahmed", "IT", 95000, "Engineer"]
}

x = "E102"

if x in employees:
    print("Employee found:", employees[x])


employees["E102"][2] = 80000


employees["E104"] = ["Zain", "AI", 90000, "Engineer"]


del employees["E103"]

print("Employees:\n")

for i in employees:
    print(i, employees[i])