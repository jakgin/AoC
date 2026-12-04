with open("in.txt") as f:
	lines = [list(line) for line in f.read().split("\n")]

points = set()

for y, line in enumerate(lines):
	for x, item in enumerate(line):
		if item == "#":
			points.add((y, x))

sol = 0

while points:
	p1 = points.pop()
	rects = 0

	for p2 in points:
		offset = (p1[0] - p2[0], p1[1] - p2[1])

		pp1 = (p1[0] + offset[1], p1[1] - offset[0])
		ppp1 = (p1[0] - offset[1], p1[1] + offset[0])
		pp2 = (p2[0] + offset[1], p2[1] - offset[0])
		ppp2 = (p2[0] - offset[1], p2[1] + offset[0])

		if pp1 in points and pp2 in points:
			rects += 1
		if ppp1 in points and ppp2 in points:
			rects += 1

	sol += rects // 2  # If there is a rectangle which has p1 then it always going to be counted twice


print(sol)
