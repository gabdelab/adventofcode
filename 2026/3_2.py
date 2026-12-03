from collections import defaultdict

filenames = ["data/3_ex_" + str(i+1) + ".txt" for i in range(8)]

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
		bottom_right_items = [k for k in grid if k[0] >= item[0] and k[1] > item[1] and k != item]

		if not bottom_right_items:
			continue

		for i in bottom_right_items:
			column_diff = i[1] - item[1]
			row_diff = i[0] - item[0]
			# print(item, bottom_right_items, column_diff, row_diff)
			if (item[0] + column_diff, item[1] - row_diff) in grid and (i[0] + column_diff, i[1] - row_diff) in grid:
				found += 1
				good_squares.append((item, i))

	print(grid, "and found", found)

