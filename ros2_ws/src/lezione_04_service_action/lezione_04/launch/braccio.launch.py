"""Avvia il server del braccio e lo mostra in RViz.

Senza finestra grafica:  ros2 launch lezione_04 braccio.launch.py rviz:=false
"""
from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    share = Path(get_package_share_directory('lezione_04'))
    urdf = (share / 'urdf' / 'braccio.urdf').read_text()
    return LaunchDescription([
        DeclareLaunchArgument('rviz', default_value='true'),
        Node(package='lezione_04', executable='server_braccio', output='screen'),
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': urdf}]),
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', str(share / 'rviz' / 'braccio.rviz')],
             condition=IfCondition(LaunchConfiguration('rviz'))),
    ])
