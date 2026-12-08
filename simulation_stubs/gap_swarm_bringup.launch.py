#!/usr/bin/env python3
"""
gap_swarm_bringup.launch.py

Public ROS 2 Jazzy + Gazebo Harmonic launch stub illustrating the 4-unit
GAP cyber-physical swarm bringup (GAPbot, GAPcrawler, GAPdrone, GAPpod)
over a simulated B.A.T.M.A.N.-adv Layer-2 mesh (bat0).

Note: Full physics meshes, CPG+PPO RL policies, and FAST-LIO2 SLAM nodes
reside in Corax CoLAB's private enterprise repository.
"""

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    world_arg = DeclareLaunchArgument(
        'world',
        default_value='gap_forest_world.sdf',
        description='Gazebo Harmonic SDF world file',
    )

    return LaunchDescription([
        world_arg,
        LogInfo(msg=['[GAP Sim2Real] Launching 4-unit swarm in Gazebo Harmonic world: ', LaunchConfiguration('world')]),
        Node(
            package='gap_mesh_comm',
            executable='swarm_communicator',
            name='gap_swarm_communicator',
            output='screen',
            parameters=[{
                'mesh_interface': 'bat0',
                'fleet_units': ['gapbot_01', 'gapcrawler_01', 'gapdrone_01', 'gappod_01'],
                'pqc_suite': 'NIST_FIPS_203_204',
            }],
        ),
    ])
