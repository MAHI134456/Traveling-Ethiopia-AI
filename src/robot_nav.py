import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time
from data.graph import relaxed_adjacency, city_coords
from src.uninformed import UninformedSearch

class RobotNavigator(Node):
    def __init__(self):
        super().__init__('ethiopia_navigator')
        # Create a publisher to the /cmd_vel topic
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.search = UninformedSearch(relaxed_adjacency)

    def execute_journey(self, start_city, goal_city):
        # 1. Calculate the path first (This defines 'path'!)
        path = self.search.bfs(start_city, goal_city)
        
        if not path:
            self.get_logger().error("No path found!")
            return

        self.get_logger().info(f"Path calculated: {' -> '.join(path)}")

        # 2. Iterate through the path
        for city in path:
            self.get_logger().info(f"Visiting city: {city}")
            
            # Send movement command
            move_cmd = Twist()
            move_cmd.linear.x = 0.3  # Speed
            self.publisher.publish(move_cmd)
            
            time.sleep(2) # Move for 2 seconds
            
            # Stop the robot at the city
            move_cmd.linear.x = 0.0
            self.publisher.publish(move_cmd)
            time.sleep(1)

def main(args=None):
    rclpy.init(args=args)
    nav = RobotNavigator()
    # Start the navigation from Addis Ababa to Harar
    nav.execute_journey("Addis Ababa", "Harar")
    rclpy.shutdown()

if __name__ == '__main__':
    main()