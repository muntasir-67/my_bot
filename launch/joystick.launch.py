from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    joy_params = os.path.join(get_package_share_directory('my_bot'),'config','joy_teleop.yaml')

    joy_node = Node(
        package='joy',
        executable='joy_node',
        parameters=[joy_params, {'device_id': 0}],
    )

    teleop_node = Node(
        package='teleop_twist_joy',
        executable='teleop_node',
        # 🔴 التصحيح هنا: يجب أن يطابق الاسم الموجود في ملف yaml
        name='teleop_twist_joy_node', 
        parameters=[joy_params],
        remappings=[('/cmd_vel', '/cmd_vel_joy')]
    )

    return LaunchDescription([
        joy_node,
        teleop_node,
    ]) 