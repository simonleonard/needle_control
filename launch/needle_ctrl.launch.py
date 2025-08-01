# Copyright (c) 2021 PickNik, Inc.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
#    * Redistributions of source code must retain the above copyright
#      notice, this list of conditions and the following disclaimer.
#
#    * Redistributions in binary form must reproduce the above copyright
#      notice, this list of conditions and the following disclaimer in the
#      documentation and/or other materials provided with the distribution.
#
#    * Neither the name of the {copyright_holder} nor the names of its
#      contributors may be used to endorse or promote products derived from
#      this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.
#
# Author: Denis Stogl

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterFile


def generate_launch_description():
    declared_arguments = []
    # General arguments
    declared_arguments.append(
        DeclareLaunchArgument(
            "description_package",
            default_value="needle_control",
            description="Description package with robot URDF/XACRO files."
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            "runtime_config_package",
            default_value="needle_control",
            description="Package with the controller\'s configuration in config folder."
         )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            "description_file",
            default_value="needle_ctrl.urdf.xacro",
            description="URDF/XACRO description file with the robot.",
        )
    )    
    declared_arguments.append(
        DeclareLaunchArgument(
            "controllers_file",
            default_value="needle_ctrl.yaml",
            description="YAML file with the controllers configuration.",
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            "tf_prefix",
            default_value='""',
            description="Prefix of the joint names, useful for "
            "multi-robot setup. If changed than also joint names in the controllers' configuration "
            "have to be updated.",
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            "activate_joint_controller",
            default_value="true",
            description="Activate loaded joint controller.",
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            "controller_spawner_timeout",
            default_value="30",
            description="Timeout used when spawning controllers.",
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            "initial_joint_controller",
            default_value="velocity_controller",
            description="Initially loaded robot controller.",
        )
    )    
    declared_arguments.append(
        DeclareLaunchArgument(
            "ndi_com_port",
            default_value="/dev/ttyUSB0",
            description="Serial port.",
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            "zaber_com_port",
            default_value="/dev/ttyUSB1",
            description="Serial port.",
        )
    )

    declared_arguments.append(
        DeclareLaunchArgument(
            'needle_type',
            default_value = 'default',
            description = 'default / stylet / smartneedle'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'zframe_config',
            default_value = 'default',
            description = 'default / test / new / old'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'sim_level',
            default_value = '1',
            description='1 = simulation (fake), 2 = real hardware'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'robot_mode',
            default_value = 'default',
            description = 'default / calibration'
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'name',
            default_value = 'smart_template',
            description = 'Name of the robot system'
        )
    )
    
    # General arguments
    description_package = LaunchConfiguration("description_package")
    runtime_config_package = LaunchConfiguration("runtime_config_package")

    description_file = LaunchConfiguration("description_file")
    controllers_file = LaunchConfiguration("controllers_file")
    
    tf_prefix = LaunchConfiguration("tf_prefix")

    ndi_com_port = LaunchConfiguration("ndi_com_port")
    zaber_com_port = LaunchConfiguration("zaber_com_port")
    
    activate_joint_controller = LaunchConfiguration("activate_joint_controller")
    controller_spawner_timeout = LaunchConfiguration("controller_spawner_timeout")
    initial_joint_controller = LaunchConfiguration("initial_joint_controller")

    arg_needle_type = LaunchConfiguration("needle_type")
    arg_zframe_config = LaunchConfiguration("arg_zframe")
    arg_sim_level = LaunchConfiguration("sim_level")
    arg_robot_mode = LaunchConfiguration("robot_mode")
    arg_name = LaunchConfiguration("name")
    
    #robot_description_content = Command(
    #    [
    #        PathJoinSubstitution([FindExecutable(name="xacro")]),
    #        " ",
    #        PathJoinSubstitution([FindPackageShare(description_package), "urdf", description_file]),
    #        " ",
    #        "tf_prefix:=",
    #        tf_prefix,
    #        " ",
    #        "ndi_com_port:=",
    #        ndi_com_port,
    #        " ",
    #        "zaber_com_port:=",
    #        zaber_com_port,
    #        " ",
    #    ]
    #)
    robot_description_content = Command([
        PathJoinSubstitution([FindExecutable(name="xacro")]),
        " ",
        PathJoinSubstitution([FindPackageShare(description_package), 'urdf', description_file]),
        " ",
        "name:=", LaunchConfiguration('name'),
        " ",
        "sim_level:=", LaunchConfiguration('sim_level'),
        " ",
        "robot_mode:=", LaunchConfiguration('robot_mode'),
        " ",
        "needle_type:=", LaunchConfiguration('needle_type'),
        " ",
        "zframe_config:=", LaunchConfiguration('zframe_config')
    ])
    robot_description = {"robot_description": robot_description_content}

    initial_joint_controllers = PathJoinSubstitution(
        [FindPackageShare(runtime_config_package), "config", controllers_file]
    )

    control_node = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[
            robot_description,
            ParameterFile(initial_joint_controllers, allow_substs=True),
        ],
        output="screen",
    )
    
    rviz_config_file = PathJoinSubstitution(
        [FindPackageShare(description_package), "rviz", "view_robot.rviz"]
    )

    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        output="both",
        parameters=[robot_description],
    )
    rviz_node = Node(
        package="rviz2",
        executable="rviz2",
        name="rviz2",
        output="log",
        arguments=["-d", rviz_config_file],
    )

    def controller_spawner(controllers, active=True):
        inactive_flags = ["--inactive"] if not active else []
        return Node(
            package="controller_manager",
            executable="spawner",
            arguments=[
                "--controller-manager",
                "/controller_manager",
                "--controller-manager-timeout",
                controller_spawner_timeout,
            ]
            + inactive_flags
            + controllers,
        )

    controllers_active = [
        "joint_state_broadcaster",
        #"broyden_controller",
        "position_controller",
        #"ndi"
    ]
    controllers_inactive = ["broyden_controller", "spacenav_controller", "velocity_controller"]

    controller_spawners = [controller_spawner(controllers_active)] + [
        controller_spawner(controllers_inactive, active=False)
    ]

    smart_template_node = Node(
        package="smart_template_cpp",
        executable="smart_template_node",
        name="smart_template_node",
	output="screen",
        parameters=[robot_description]
    )

    world_pose_node = Node(
        package='smart_template_cpp',
        executable='world_pose_listener',
        name='world_pose_listener',
        output='screen',
    )

    ndi_broadcaster = Node(
        package='tf2_ndi',
        executable='tf2_broadcaster',
        name='tf2_broadcaster',
        output='screen',
        parameters=[{"reference_frame": "zframe"}]
    )
    
    ndi_publisher = Node(
        package='tf2_ndi',
        executable='point_publisher',
        name='point_publisher',
        output='screen',
        parameters=[{"reference_frame": "zframe"},
                    {"tracked_frame": "needle"}]
    )
    
    nodes_to_start = [
        control_node,        
        robot_state_publisher_node,
        #rviz_node,
        smart_template_node,
        world_pose_node,
        #ndi_publisher,
        #ndi_broadcaster,
    ] + controller_spawners

    return LaunchDescription(declared_arguments + nodes_to_start)
