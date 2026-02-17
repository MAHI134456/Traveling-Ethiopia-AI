import heapq

class InformedSearch:
    def __init__(self, graph):
        self.graph = graph

    def ucs(self, start, goal):
        # Priority Queue based on path cost g(n)
        frontier = [(0, start, [start])] # (cost, current, path)
        visited = {}
        while frontier:
            cost, current, path = heapq.heappop(frontier)
            if current == goal: return path, cost
            if current in visited and visited[current] <= cost: continue
            visited[current] = cost
            for neighbor, weight in self.graph.get(current, []):
                heapq.heappush(frontier, (cost + weight, neighbor, path + [neighbor]))
        return None

    def a_star(self, start, goal):
        # Priority Queue based on f(n) = g(n) + h(n)
        # graph format: {city: (h_val, [(neighbor, cost), ...])}
        start_h = self.graph[start][0]
        frontier = [(start_h, 0, start, [start])] # (f, g, current, path)
        visited = {}
        while frontier:
            f, g, current, path = heapq.heappop(frontier)
            if current == goal: return path, g
            if current in visited and visited[current] <= g: continue
            visited[current] = g
            for neighbor, weight in self.graph[current][1]:
                new_g = g + weight
                new_f = new_g + self.graph[neighbor][0] # h is at index 0
                heapq.heappush(frontier, (new_f, new_g, neighbor, path + [neighbor]))
        return None