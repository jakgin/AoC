import re

# DFS with memorization
# We end the branch if we meet explored number

VALUE = re.compile(r"\[(\d)\]")
VALUE_MUL = re.compile(r"\[\*(\d)\]")
VALUE_DIV = re.compile(r"\[/(\d)\]")
VALUE_CONV = re.compile(r"\[(\d)\->(\d)\]")


def press(curr: str, op: str) -> str:
	if op == "[bksp]":
		if len(curr) == 1:
			curr = "0"
		else:
			curr = curr[:-1]
	elif op == "[oct]":
		next = oct(int(curr))[2:]
		if len(next) <= 4:
			curr = next
	elif (m := re.fullmatch(VALUE, op)) is not None:
		if len(curr) < 4:
			v = m.group(1)
			if curr == "0":
				curr = v
			else:
				curr += v
	elif (m := re.fullmatch(VALUE_MUL, op)) is not None:
		v = m.group(1)
		v = int(v) * int(curr)
		if len(str(v)) <= 4:
			curr = str(v)
	elif (m := re.fullmatch(VALUE_DIV, op)) is not None:
		v = m.group(1)
		curr = str(int(curr) // int(v))
	elif (m := re.fullmatch(VALUE_CONV, op)) is not None:
		x = m.group(1)
		y = m.group(2)
		curr = curr.replace(x, y)

	return curr


if __name__ == "__main__":
	with open("in.txt") as f:
		line = f.readline()
		instructions = line.split(" ")

	m = set("0")
	screens = ["0"]

	while screens:
		screen = screens.pop()
		for instruction in instructions:
			next = press(screen, instruction)
			if next not in m:
				m.add(next)
				screens.append(next)

	print(sum(int(n) for n in m))
