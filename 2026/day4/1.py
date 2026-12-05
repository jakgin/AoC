with open("in.txt") as f:
	lines = f.read().split("\n")

sol = 0

for line in lines:
	letters = set(line)
	letters.discard("?")
	local_sol = len(letters) if len(letters) > 0 else 1

	while local_sol < len(line):
		match = True
		for i, c in enumerate(line):
			if c == "?":
				continue
			# Check if the same latters or ? are on that positions
			pos = i % local_sol
			for ii, cc in enumerate(line):
				pos2 = ii % local_sol
				if pos != pos2:
					continue
				if not (cc == "?" or cc == c):
					match = False
					break
			if not match:
				local_sol += 1
				break
		if match:
			break

	# print(local_sol, end=" ")
	sol += local_sol

print()
print(sol)
