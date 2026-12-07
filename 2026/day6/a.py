from collections import defaultdict, deque
from math import ceil, sqrt

with open("in.txt") as f:
	lines = f.read().split("\n")

graph: defaultdict[str, set[str]] = defaultdict(set)
weights = {}

for line in lines:
	l, r = line.split("-")
	r = r.split(",")
	for n in r:
		graph[n].add(l)
		graph[l].add(n)
		weights[n] = 1
		weights[l] = 1

edge = ""
for k, v in graph.items():
	if len(v) == 2:
		edge = k
		break

seen = {edge}
q = deque([edge])
iters = len(graph) // 2 + ceil(int(sqrt(len(graph))) / 2)

for i in range(iters):
	node = q.popleft()
	weight = 0
	for n in graph[node]:
		weight += weights[n]
		if n not in seen:
			seen.add(n)
			q.append(n)
	weights[node] = weight

# for k in sorted(weights, key=lambda k: weights[k]):
# 	if weights[k] > 1:
# 		print(k, weights[k])

print(max(weights, key=lambda k: weights[k]))
