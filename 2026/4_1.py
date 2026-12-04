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
for row in content:
	row = row.strip()
	chars_in_row = set(row)
	if chars_in_row == {"?"} or "?" in chars_in_row and len(chars_in_row) == 2:
		subtotal = 1
	elif "?" not in chars_in_row:
		subtotal = find_shortest_repetition_path(row) 																																		
	else:
		chars_in_row.remove("?")
		subtotal = min(find_shortest_repetition_path(string) for string in return_all_variants(row, chars_in_row))

	print(row, subtotal)
	total += subtotal

print(total)