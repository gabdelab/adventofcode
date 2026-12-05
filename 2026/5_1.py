filename = "data/5.txt"

with open(filename, 'r') as file:
	content = file.readlines()[0]

def appends(number, to_append, yolo):
	if number == 0:
		return to_append
	return number * 10 + to_append

def multiplies(number, to_mutiply, yolo):
	return number * to_mutiply

def divides(number, to_divide, yolo):
	return number // to_divide

def replaces(number, to_replace, replacement):
	a = [i for i in str(number)]
	for index, i in enumerate(a):
		if i == str(to_replace):
			a[index] = str(replacement)
	return int("".join(a))

def bksp(number, yolo, yolo2):
	if number < 10:
		return 0
	return int("".join([i for i in str(number)][:-1]))

def octs(number, yolo=0, yolo2=0):
	return int(oct(number)[2:])

possibilities = []
for i in content.split(" "):
	value = i[1:-1]

	try:
		possibilities.append((appends, int(value), 0))
	except ValueError:
		if value[0] == "*":
			possibilities.append((multiplies, int(value[1:]), 0))
		elif value[0] == "/":
			possibilities.append((divides, int(value[1:]), 0))
		elif value == "oct":
			possibilities.append((octs, 0, 0))
		elif value == "bksp":
			possibilities.append((bksp, 0, 0))
		else:
			emplacement = value.find("->")
			to_replace = value[:emplacement]
			replacement = value[emplacement+2:]
			possibilities.append((replaces, int(to_replace), int(replacement)))

print(possibilities)
reachable = [0]
new_reachable = []
# Round 1
for i in possibilities:
	for j in reachable:
		new_reachable.append(i[0](j, i[1], i[2]))

reachable += new_reachable
reachable = list(set(reachable))
new_reachable = []
# Round 2
for i in possibilities:
	for j in reachable:
		new_reachable.append(i[0](j, i[1], i[2]))

reachable += new_reachable
reachable = list(set(reachable))

print(sorted(reachable))

new_reachable = []
# Round 3
for i in possibilities:
	for j in reachable:
		new_reachable.append(i[0](j, i[1], i[2]))

reachable += new_reachable
reachable = list(set(reachable))

print(sorted(reachable))
print(sum(reachable))


