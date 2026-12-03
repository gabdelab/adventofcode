from collections import defaultdict

# filenames = ["data/3_ex_" + str(i+1) + ".txt" for i in range(10)]

filenames = ["data/3.txt"]
for filename in filenames:

	found = 0
	grid = []

	with open(filename, 'r') as file:
		content = file.readlines()

	for i, row in enumerate(content):
		for j, item in enumerate(row):
			if item == "#":
				grid.append((i, j))

	good_squares = []
	for item in grid:
		same_line_items = [k for k in grid if k[0] == item[0] and k[1] > item[1]]

		if not same_line_items:
			continue

		for i in same_line_items:
			diff = i[1] - item[1]
			if (item[0] + diff, item[1]) in grid and (item[0] + diff, item[1] + diff) in grid:
				found += 1
				good_squares.append((item, diff))

	print(grid, "and found", good_squares, found)

