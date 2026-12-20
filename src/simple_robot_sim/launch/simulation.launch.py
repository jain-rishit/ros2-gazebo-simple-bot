"""Start Gazebo, ROS bridges, and an optional ROS circle controller."""
import os
import shlex

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction, SetEnvironmentVariable
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def launch_simulation(context):
    share = get_package_share_directory('simple_robot_sim')
    gui = LaunchConfiguration('gui').perform(context).lower() in ('true', '1', 'yes')
    args = ['-r', '-v', '3']
    if gui:
        args += ['--gui-config', os.path.join(share, 'config', 'gui.config')]
    else:
        args += ['-s']
    args.append(os.path.join(share, 'worlds', 'demo.sdf'))
    return [
        SetEnvironmentVariable(
            'GZ_SIM_RESOURCE_PATH',
            os.pathsep.join(filter(None, [os.path.join(share, 'models'), os.environ.get('GZ_SIM_RESOURCE_PATH', '')]))),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py')),
            launch_arguments={'gz_args': shlex.join(args), 'on_exit_shutdown': 'true'}.items()),
        Node(
            package='ros_gz_bridge', executable='parameter_bridge', name='simulation_bridge', output='screen',
            parameters=[{'config_file': os.path.join(share, 'config', 'bridge.yaml'), 'use_sim_time': True}]),
        Node(
            package='simple_robot_sim', executable='drive_demo', namespace='simple_bot', output='screen',
            condition=IfCondition(LaunchConfiguration('demo')),
            parameters=[{
                'use_sim_time': True,
                'duration': ParameterValue(LaunchConfiguration('duration'), value_type=float),
                'linear_speed': 0.25,
                'angular_speed': 0.22,
            }]),
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('gui', default_value='true', description='Show the Gazebo window.'),
        DeclareLaunchArgument('demo', default_value='true', description='Drive automatically in a circle.'),
        DeclareLaunchArgument('duration', default_value='0.0', description='Seconds of simulated driving; 0 repeats until stopped.'),
        OpaqueFunction(function=launch_simulation),
    ])
