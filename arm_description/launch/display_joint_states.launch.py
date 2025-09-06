import os
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, Command
from launch.conditions import IfCondition, UnlessCondition
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # Obtener la ruta del paquete
    pkg_share = get_package_share_directory('arm_description')
    
    # Rutas
    default_model_path = os.path.join(pkg_share, 'urdf/arm.urdf')
    
    # Parámetros de lanzamiento
    urdf_model = LaunchConfiguration('urdf_model')
    
    # Declaración de argumentos
    declare_urdf_model_path_cmd = DeclareLaunchArgument(
        'urdf_model',
        default_value=default_model_path,
        description='Ruta absoluta al archivo URDF del robot')
    
    # Node for robot_state_publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': Command(['xacro ', urdf_model])}],
        output='screen'
    )
    
    # Node for joint_state_publisher
    joint_state_publisher_node = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen'
    )
    
    # Node for joint_state_publisher_gui
    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        output='screen'
    )
    
    # Nodes para visualizar en RViz
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen'
    )
    
    # Launch description
    return LaunchDescription([
        declare_urdf_model_path_cmd,
        robot_state_publisher_node,
        joint_state_publisher_node,
        joint_state_publisher_gui_node,
        rviz_node
    ])
