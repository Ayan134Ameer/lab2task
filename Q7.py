cart = {
    "P101": [120000, 1],
    "P102": [2500, 2]
}

cart["P101"][1] = 3


cart["P103"] = [5000, 1]


del cart["P102"]


total = 0

for k in cart:
    price = cart[k][0]
    quantity = cart[k][1]

    total = total + price * quantity


print("Cart:", cart)
print("Total price:", total)