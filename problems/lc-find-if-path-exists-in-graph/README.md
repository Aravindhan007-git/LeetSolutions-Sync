# Find if Path Exists in Graph

| Field | Value |
|-------|-------|
| Difficulty | Easy |
| Platform | Leetcode |
| Problem ID | `lc-find-if-path-exists-in-graph` |
| Topics | Depth-First Search, Breadth-First Search, Union Find, Graph Theory |
| Solved | 2026-12-03 |
| Runtime | 438 ms (beats 45.88999999999976%) |
| Memory | 96.5 MB (beats 62.675199999999776%) |

## Problem Statement

There is a **bi-directional** graph with `n` vertices, where each vertex is labeled from `0` to `n - 1` (**inclusive**). The edges in the graph are represented as a 2D integer array `edges`, where each `edges[i] = [ui, vi]` denotes a bi-directional edge between vertex `ui` and vertex `vi`. Every vertex pair is connected by **at most one** edge, and no vertex has an edge to itself.

You want to determine if there is a **valid path** that exists from vertex `source` to vertex `destination`.

Given `edges` and the integers `n`, `source`, and `destination`, return `true`_ if there is a **valid path** from _`source`_ to _`destination`_, or _`false`_ otherwise__._

 

**Example 1:**

**Input:** n = 3, edges = [[0,1],[1,2],[2,0]], source = 0, destination = 2
**Output:** true
**Explanation:** There are two paths from vertex 0 to vertex 2:
- 0 &rarr; 1 &rarr; 2
- 0 &rarr; 2

**Example 2:**

**Input:** n = 6, edges = [[0,1],[0,2],[3,5],[5,4],[4,3]], source = 0, destination = 5
**Output:** false
**Explanation:** There is no path from vertex 0 to vertex 5.

 

**Constraints:**

	- `1 <= n <= 2 * 105`

	- `0 <= edges.length <= 2 * 105`

	- `edges[i].length == 2`

	- `0 <= ui, vi <= n - 1`

	- `ui != vi`

	- `0 <= source, destination <= n - 1`

	- There are no duplicate edges.

	- There are no self edges.

## Solutions

```Python3
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        from collections import deque
        m = len(edges)
        graph = {}
        def add_node(node):
            if node not in graph:
                graph[node] = []

        def add_edge(s,d):
            add_node(s)
            add_node(d)
            graph[s].append(d)
            graph[d].append(s)

        for v in edges:
            x,y = v
            add_edge(x,y)

        for node in graph:
            graph[node].sort()

        def bfs(st_node, is_valid, is_goal, get_neighbors):
            queue = deque()
            queue.append(st_node)
            visited = set()
            res = []

            while queue:
                current = queue.popleft()

                if current in visited:
                    continue
                if not is_valid(current):
                    continue
                if is_goal(current):
                    return True

                visited.add(current)
                res.append(current)
                
                for neigh in get_neighbors(current):
                    if neigh not in visited:
                        queue.append(neigh)

            return False

        return bfs(source,
                    lambda node: True,
                    lambda node: node == destination,
                    lambda node: graph.get(node,[]))
```
