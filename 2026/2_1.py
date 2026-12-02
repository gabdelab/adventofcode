from collections import defaultdict

filename = "data/2.txt"
pattern = "roygbv"

print(pattern)

with open(filename, 'r') as file:
	content = file.readlines()

total = 0
previous_pos = 0

for i in content:
	for j in i:

		next_pos = pattern.index(j)

		subtotal = (next_pos - previous_pos - 1) % 6 + 1
		print("added", subtotal, "on item", j)
		total += subtotal

		previous_pos = next_pos

print(total)