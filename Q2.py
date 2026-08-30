products = {
    "P101": ["Laptop", "Electronics", 120000, 5],
    "P102": ["Mouse", "Accessories", 2500, 10],
    "P103": ["Keyboard", "Accessories", 5000, 0],
    "P104": ["Phone", "Electronics", 85000, 3]
}

x = "P102"

if x in products:
    print("Product:", products[x])


products["P102"][2] = 2200


products["P102"][3] = 15

print("Updated product:", products["P102"])

print("\nOut of stock:")

for i in products:
    if products[i][3] == 0:
        print(products[i][0])