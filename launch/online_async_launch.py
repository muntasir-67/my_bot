import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    
    # تحديد مكان ملف الإعدادات
    # تأكد أن اسم الباكيج هنا هو اسم الباكيج الخاص بك (my_bot)
    config_dir = os.path.join(get_package_share_directory('my_bot'), 'config')
    config_file = os.path.join(config_dir, 'mapper_params_online_async.yaml')

    return LaunchDescription([
        Node(
            package='slam_toolbox',
            executable='async_slam_toolbox_node',
            name='slam_toolbox',
            output='screen',
            parameters=[
                config_file,
                {'use_sim_time': True} # تأكيد إضافي لتوقيت المحاكاة
            ]
        )
    ]) 