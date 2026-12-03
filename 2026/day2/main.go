package main

import (
	"fmt"
	"os"
)

func main() {
	sol2()
}

func sol1() {
	data, _ := os.ReadFile("in.txt")
	line := string(data)

	var seq = map[string]int{
		"r": 0,
		"o": 1,
		"y": 2,
		"g": 3,
		"b": 4,
		"v": 5,
	}

	dist := 0
	curr := seq["r"]

	for _, step := range line {
		instruction := seq[string(step)]
		d := instruction - curr
		if d <= 0 {
			d += len(seq)
		}
		dist += d
		curr = instruction
	}

	fmt.Println(dist)
}

func sol2() {
	data, _ := os.ReadFile("in.txt")
	line := string(data)

	var seq = map[string]int{
		"r": 0,
		"o": 1,
		"y": 2,
		"g": 3,
		"b": 4,
		"v": 5,
	}

	var resources = map[string]int{}

	for _, step := range line {
		resources[string(step)]++
	}

	dist := 0
	curr := "r"

	for range line {
		var best_resource string
		var best_dist int

		for resource, count := range resources {
			if count <= 0 {
				continue
			}
			d := seq[resource] - seq[string(curr)]
			if d <= 0 {
				d += len(seq)
			}
			if d > best_dist {
				best_dist = d
				best_resource = resource
			}
		}

		dist += best_dist
		resources[best_resource]--
		curr = best_resource
	}

	fmt.Println(dist)
}
