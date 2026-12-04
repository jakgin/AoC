import text from "./in.txt"

const map: string[] = text.split("\n")

const trees = [];
const squares = [];

for (let y = 0; y < map.length; y++) {
	for (let x = 0; x < map[y].length; x++) {
		if (map[y][x] === "#") {
			trees.push({ y, x })
		}
	}
}

while (trees.length > 0) {
	let item = trees.pop()
	const xs = trees.filter((tree) => tree.x === item?.x)
	const ys = trees.filter((tree) => tree.y === item?.y)

	for (const x of xs) {
		for (const y of ys) {
			const point = {y: x.y, x: y.x}
			for (const tree of trees) {
				// console.log(`point: (${point.y}, ${point.x}), tree: (${tree.y}, ${tree.x})`)
				if (tree.x === point.x && tree.y === point.y) {
					if (Math.abs(item!.x - point.x) === Math.abs(item!.y - point.y)) {
						squares.push(point);
					}
					continue;
				}
			}
		}
	}
}

console.log(squares)
console.log(squares.length)
