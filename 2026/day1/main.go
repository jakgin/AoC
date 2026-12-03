package main

import (
	"fmt"
	"os"
	"slices"
	"strconv"
	"strings"
)

type Pair struct {
	k string
	v int
}

func main() {
	f, _ := os.ReadFile("input.txt")
	lines := strings.Split(string(f), "\n")

	m := map[string]int{}

	for _, line := range lines {
		m[line]++
	}

	items := []Pair{}
	for k, v := range m {
		items = append(items, Pair{k, v})
	}

	slices.SortFunc(items, func(a, b Pair) int {
		return a.v - b.v
	})

	a, _ := strconv.Atoi(items[0].k)
	b, _ := strconv.Atoi(items[1].k)
	c, _ := strconv.Atoi(items[2].k)
	fmt.Println(a * b * c)
}
