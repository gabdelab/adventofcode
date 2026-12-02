from collections import defaultdict

filename = "data/2.txt"
pattern = "roygbv"
sorting_pattern = "oygbvr"
print(pattern)

with open(filename, 'r') as file:
	content = file.readlines()[0]

content = sorted(content, key = lambda i: -sorting_pattern.index(i))

total = 0
previous_pos = 0

print(content) 
for j in content:

	next_pos = pattern.index(j)

	subtotal = (next_pos - previous_pos - 1) % 6 + 1
	print("added", subtotal, "on item", j)
	total += subtotal

	previous_pos = next_pos

print(total)