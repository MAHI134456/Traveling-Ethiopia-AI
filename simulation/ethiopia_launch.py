import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # Use absolute path to avoid 'None' errors
    world_path = os.path.expanduser('~/Traveling-Ethiopia-AI/simulation/ethiopia.world')
    
    # Check if file exists to prevent silent failure
    if not os.path.exists(world_path):
        print(f"ERROR: World file not found at {world_path}")

    return LaunchDescription([
        # 1. Open Gazebo Sim
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([
                os.path.join(get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')
            ]),
            launch_arguments={'gz_args': f'-r {world_path}'}.items(),
        ),

        # 2. Spawn Robot Node
        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=[
                '-name', 'ethiopia_bot',
                '-file', os.path.expanduser('~/Traveling-Ethiopia-AI/src/robot.urdf'),
                '-x', '0', '-y', '0', '-z', '0.2'
            ],
            output='screen',
        ),
    ])