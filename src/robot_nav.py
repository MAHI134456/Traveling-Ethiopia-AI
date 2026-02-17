from uninformed import UninformedSearch
# Import ROS libraries here

class RobotNavigator:
    def __init__(self, graph, city_coords):
        self.engine = UninformedSearch(graph)
        self.coords = city_coords # Cartesian coordinates from your .world file

    def drive_to_goal(self, start, goal):
        path = self.engine.bfs(start, goal) # Use BFS for relaxed search
        for city in path:
            x, y = self.coords[city]
            # Code to send (x, y) to robot motors
            print(f"Robot moving to {city} at ({x}, {y})")