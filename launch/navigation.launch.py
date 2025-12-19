import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # تحديد مكان ملف الإعدادات الذي نسخناه
    package_name = 'my_bot' # <---  اسم حزمi
    
    # نستخدم ملف الملاحة الجاهز من ROS2
    nav2_launch_file_dir = os.path.join(get_package_share_directory('nav2_bringup'), 'launch')
    
    # مسار ملف الإعدادات الخاص بنا
    params_file = os.path.join(get_package_share_directory(package_name), 'config', 'my_nav2_params.yaml')

    return LaunchDescription([
        # استدعاء ملف bringup_launch.py الرسمي
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([nav2_launch_file_dir, '/bringup_launch.py']),
            launch_arguments={
                'map': '', # سنتركه فارغاً حالياً لأننا لم نرسم خريطة بعد
                'params_file': params_file,
                'use_sim_time': 'true', # مهم جداً في المحاكاة
            }.items(),
        ),
    ])