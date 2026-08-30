a = {101, 102, 103, 104, 105}
b = {103, 104, 106, 107}

both = a & b
only_a = a - b
only_b = b - a
Unique = a | b

print("Both courses:", both)

print("Only Course A:", only_a)
print("Only Course B:", only_b)

print("All unique students:", Unique)