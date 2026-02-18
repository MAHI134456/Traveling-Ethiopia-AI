# Traveling Ethiopia AI: Uninformed Search & Robotics Simulation

This project implements AI search algorithms (BFS and DFS) to solve navigation problems across major Ethiopian cities. It features a custom-built ROS 2 Jazzy simulation environment on Ubuntu 24.04, visualizing the "Relaxed Search" problem where a robot traverses a graph of cities.

## 🚀 Features
- **Search Algorithms**: Implementation of Breadth-First Search (BFS) and Depth-First Search (DFS).
- **Graph Data**: Adjacency lists for Ethiopian cities with realistic coordinates.
- **ROS 2 Integration**: A complete ROS 2 Jazzy workspace with `rclpy` nodes.
- **Physics Simulation**: Custom Gazebo (GZ Sim) world featuring 3D city markers and a differential drive robot.

## 📁 Project Structure
- `data/`: Contains `graphs.py` with adjacency lists and city coordinates.
- `src/`: 
  - `uninformed.py`: The AI engine (BFS/DFS logic).
  - `robot_nav.py`: The ROS 2 Navigator node.
  - `robot.urdf`: The physical robot description.
  - `adversarial.py`:The adverserial logic
  - `informed.py`:The A* logic

- `simulation/`:
  - `ethiopia.world`: The 3D environment for Gazebo.
  - `ethiopia_launch.py`: The Python-based launch system.

- `generate_world.py` : The world generator from city_recordes in `graph.py`
- `test_logic.py`: The logic for testing each algorithm

## 🛠️ Setup Instructions

### 1. Prerequisites
- Ubuntu 24.04 (Noble Numbat)
- ROS 2 Jazzy Jalisco
- Gazebo Sim (GZ Sim)

### 2. Installation
```bash
# Clone the repository
git clone [https://github.com/](https://github.com/)[YOUR_USERNAME]/Traveling-Ethiopia-AI.git
cd Traveling-Ethiopia-AI

# Create virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

```

### 3. Running the Simulation

To run the AI-guided robot, follow these steps in separate terminals:

#### Terminal 1: Launch Gazebo
```bash
export LD_PRELOAD=/lib/x86_64-linux-gnu/libpthread.so.0
source /opt/ros/jazzy/setup.bash
ros2 launch simulation/ethiopia_launch.py
```

#### Terminal 2: Run AI Navigator
```bash
source venv/bin/activate
source /opt/ros/jazzy/setup.bash
export PYTHONPATH=$PYTHONPATH:.
python3 src/robot_nav.py
```
## 📊 Logic & Methodology

The project solves the Relaxed Search Problem. Unlike a standard path, the robot uses BFS to find the shortest number of hops between Ethiopian cities. The robot_nav node translates the search path into geometry_msgs/Twist messages to control the robot in the simulator.
