with open("in.txt") as f:
	line = f.read().replace("\n", "")


letters = set(line)
letters.discard("?")
sol = len(letters) if len(letters) > 0 else 1

while sol < len(line):
	match = True
	for i in range(sol):
		c = line[i]
		if c == "?":
			continue
		# Check if the same latters or ? are on that positions
		pos = i % sol
		for ii, cc in enumerate(line):
			pos2 = ii % sol
			if pos != pos2:
				continue
			if not (cc == "?" or cc == c):
				match = False
				break
		if not match:
			sol += 1
			break
	if match:
		break

print(sol)