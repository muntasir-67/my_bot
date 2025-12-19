import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    
    # نستخدم ملف الإعدادات الجاهز الخاص بـ SLAM Toolbox
    config_file = os.path.join(
        get_package_share_directory('slam_toolbox'),
        'config',
        'mapper_params_online_async.yaml'
    )

    return LaunchDescription([
        Node(
            package='slam_toolbox',
            executable='async_slam_toolbox_node',
            name='slam_toolbox',
            output='screen',
            parameters=[
                config_file,
                {'use_sim_time': True} # تفعيل وقت المحاكاة لضمان التزامن
            ],
            # الحل الجذري: إعادة توجيه odom ليعمل مع ros2_control
            remappings=[
                ('/odom', '/diff_cont/odom'),
                ('/scan', '/scan')
            ]
        )
    ])
