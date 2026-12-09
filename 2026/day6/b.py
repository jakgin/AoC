from collections import defaultdict, deque
from math import sqrt

# coords_check = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
coords_check = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

with open("in.txt") as f:
	lines = f.read().split("\n")

graph: defaultdict[str, set[str]] = defaultdict(set)
graph_rotations: list[dict[str, tuple[int, int]]] = []
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # [up, right, down, left]

for line in lines:
	l, r = line.split("-")
	r = r.split(",")
	for n in r:
		graph[n].add(l)
		graph[l].add(n)

edges: list[str] = []
for k, v in graph.items():
	if len(v) == 2:
		edges.append(k)

for edge in edges:
	edge_nbs = list(graph[edge])
	coords1 = {edge: (0, 0), edge_nbs[0]: (1, 0), edge_nbs[1]: (0, 1)}
	coords2 = {edge: (0, 0), edge_nbs[0]: (0, 1), edge_nbs[1]: (1, 0)}
	possible_coords = [coords1, coords2]

	for coords in possible_coords:
		q = deque([edge_nbs[0], edge_nbs[1]])

		while q:
			node = q.popleft()
			nbs = []
			for nb in graph[node]:
				if nb not in coords:
					nbs.append(nb)
					if nb not in q:  # Ah that is bad - we shouldn't do that
						q.append(nb)

			if not nbs:
				continue

			if len(nbs) == 1:
				# The move is eighter right (0, 1) or down (1, 0)
				move = (1, 0)
				for nb in graph[node]:
					if coords.get(nb) == (
						coords[node][0] + move[0],
						coords[node][1] + move[1],
					):
						move = (0, 1)
						break

				# Check if we don't go outside
				if coords[node][0] + move[0] >= sqrt(len(graph)):
					move = (0, 1)

				coords[nbs[0]] = (coords[node][0] + move[0], coords[node][1] + move[1])
				continue

			# Case with len(nbs) == 2
			pivot1_coords = (coords[node][0] - 1, coords[node][1] + 1)
			pivot2_coords = (coords[node][0] + 1, coords[node][1] - 1)
			pivots: list[str] = []
			for nb in graph[node]:
				if not coords.get(nb):
					continue
				# Is a back node
				nbs2 = graph[nb]
				for nb2 in nbs2:
					if coords.get(nb2) in (pivot1_coords, pivot2_coords):
						pivots.append(nb2)

			for nb in nbs:
				nbs2 = graph[nb]
				for piv in pivots:
					if piv not in nbs2:
						continue
					# There is connection between nb nad piv
					offset = (
						coords[piv][0] - coords[node][0],
						coords[piv][1] - coords[node][1],
					)  # offset from node to piv
					if offset[0] < 0:
						coords[nb] = (coords[node][0], coords[node][1] + 1)
					else:
						coords[nb] = (coords[node][0] + 1, coords[node][1])

			# As a special case process the node again
			q.appendleft(node)

		graph_rotations.append(coords)


# show the graph
# for g in graph_rotations:
# 	grid = []
# 	for row in range(3):
# 		grid.append([])
# 		for col in range(3):
# 			grid[row].append(0)

# 	for k, v in g.items():
# 		grid[v[0]][v[1]] = int(k)

# 	for row in grid:
# 		print(row)
# 	print()

for gr in graph_rotations:
	offset = (
		coords_check["1"][0] - gr["1"][0],
		coords_check["1"][1] - gr["1"][1],
	)

	count = 0

	for k, v in coords_check.items():
		calculated = (gr[k][0] + offset[0], gr[k][1] + offset[1])
		want = v
		if calculated == want:
			count += 1

	if count == 3:
		y, x = gr["2026"]
		print(y + offset[0], x + offset[1], sep=",")
		break
