from collections import deque

class UninformedSearch:
    def __init__(self, graph):
        self.graph = graph

    def bfs(self, start, goal):
        # FIFO Queue for layer-by-layer search
        frontier = deque([(start, [start])])
        visited = set()
        while frontier:
            current, path = frontier.popleft()
            if current == goal: return path
            if current not in visited:
                visited.add(current)
                for neighbor in self.graph.get(current, []):
                    frontier.append((neighbor, path + [neighbor]))
        return None

    def dfs(self, start, goal):
        # LIFO Stack for deep-dive search
        frontier = [(start, [start])]
        visited = set()
        while frontier:
            current, path = frontier.pop()
            if current == goal: return path
            if current not in visited:
                visited.add(current)
                for neighbor in self.graph.get(current, []):
                    frontier.append((neighbor, path + [neighbor]))
        return None