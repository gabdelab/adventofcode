from collections import defaultdict
from itertools import permutations

filename = "data/4.txt"

choices = ['r', 'o', 'y', 'g', 'b', 'v']


with open(filename, 'r') as file:
	content = file.readlines()

def repeats(pattern, string):
	if pattern == string:
		return True
	if len(pattern) == len(string) and pattern != string:
		return False
	if len(pattern) < len(string):
		return pattern == string[:len(pattern)] and repeats(pattern, string[len(pattern):])
	return string == pattern[:len(string)]

print(repeats("rgb", "rgbrgbrgbr"))
def find_shortest_repetition_path(row):
	if len(row) == 1:
		return 1
	nb_chars = 1
	while nb_chars <= len(row):
		if repeats(row[:nb_chars], row):
			return nb_chars
		nb_chars += 1
	return len(row)

def return_all_variants(string_with_question_marks, candidate_list):
	out = []
	for index, i in enumerate(string_with_question_marks):
		if i != "?":
			out.append([i]*len(candidate_list))
		else:
			out.append(candidate_list)

	strings = []
	while out:
		first_item = out.pop()
		if not strings:
			strings = first_item
			continue
		new_strings = []
		for i in strings:
			new_strings.extend([i+str(j) for j in first_item])
		strings = new_strings

	return strings


total = 0

inputs = ""
for row in content:
	row = row.strip()
	inputs += row

row = inputs
print(row)


min_len = 1

while min_len < len(row):
	print(min_len)
	# if min_len == 3 for ex tu prends les item 0, 3, 6, 9 et tu check que le set fait 1 lettre + "?". Si oui et pareil pour 1, 4, 7, ... et 2, 5, 8, ... alors true et tu as trouvé min_length, else tu sors
	found = True
	for i in range(min_len):
		all_modulos_i = set()
		for k in range(len(row)):
			if min_len * k + i <= len(row) - 1:
				all_modulos_i.add(row[min_len*k + i])
		all_modulos_i.remove("?")
		if len(all_modulos_i) > 1:
			found = False
			break

	if found == True:
		break

	min_len += 1

print(min_len)