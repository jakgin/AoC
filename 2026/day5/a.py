import re
from itertools import chain, product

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
		curr = oct(int(curr))[2:]
	elif (m := re.fullmatch(VALUE, op)) is not None:
		v = m.group(1)
		if curr == "0":
			curr = v
		else:
			curr += v
	elif (m := re.fullmatch(VALUE_MUL, op)) is not None:
		v = m.group(1)
		curr = str(int(v) * int(curr))
	elif (m := re.fullmatch(VALUE_DIV, op)) is not None:
		v = m.group(1)
		curr = str(int(curr) // int(v))
	elif (m := re.fullmatch(VALUE_CONV, op)) is not None:
		x = m.group(1)
		y = m.group(2)
		curr = curr.replace(x, y)

	return curr


def press_multiple(curr: str, ops: list[str]) -> str:
	for op in ops:
		curr = press(curr, op)
	return curr


if __name__ == "__main__":
	with open("in.txt") as f:
		line = f.readline()
		ins = line.split(" ")

	combinations = list(
		chain.from_iterable(product(ins, repeat=r) for r in range(1, 4))
	)

	sol = set()

	for c in combinations:
		sol.add(int(press_multiple("0", list(c))))

	# print(sorted(sol))
	print(sum(sol))
