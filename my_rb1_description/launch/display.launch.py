import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue

# ROS2 Launch System will look for this function definition #
def generate_launch_description():

    # Get Package Description and Directory #
    package_description = "my_rb1_description"
    package_directory = get_package_share_directory(package_description)

    # Path to the URDF file #
    urdf_file = os.path.join(package_directory, "urdf", "my_rb1_robot.urdf")
    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    

    # --- Nodes ---

    # 1. robot_state_publisher: publishes TF from URDF #
    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="screen",
        parameters=[
            {"robot_description": robot_description}
            ]
        )

    
    # 2. joint_state_publisher_gui #
    joint_state_publisher_gui_node = Node(
        package="joint_state_publisher_gui",
        executable="joint_state_publisher_gui",
        name="joint_state_publisher_gui",
        output="screen"
        )

    # 3. rviz2: visualization tool #
    rviz2_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="screen"
        )

    # Create and Return the Launch Description Object #
    return LaunchDescription([
        
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz2_node,
        ])
