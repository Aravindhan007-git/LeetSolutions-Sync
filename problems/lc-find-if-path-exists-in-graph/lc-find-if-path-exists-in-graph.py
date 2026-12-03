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