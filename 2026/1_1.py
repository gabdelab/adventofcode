from collections import defaultdict

filename = "data/1.txt"

with open(filename, 'rb') as file:
	content = file.readlines()

out = defaultdict(int)
total = 1

for i in content:
	out[int(i)] += 1

print(out)

sorted_values = sorted(out.values(), reverse=True)[:3]

for k,v in out.items():
	if v in sorted_values:
		total *= k

print(total)