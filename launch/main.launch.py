import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    pkg_name = 'my_bot'
    pkg_share = get_package_share_directory(pkg_name)
    nav2_share = get_package_share_directory('nav2_bringup') # نحتاج مسار حزمة الملاحة الأصلية
    
    # مسارات الملفات
    map_file_path = os.path.join(pkg_share, 'maps', 'my_map.yaml')
    rviz_config_path = os.path.join(pkg_share, 'config', 'main.rviz')
    
    # 🟢 الحل هنا: تحديد مسار ملف الإعدادات الافتراضي من حزمة Nav2 نفسها
    default_nav2_params_file = os.path.join(nav2_share, 'params', 'nav2_params.yaml')

    # 1. تشغيل المحاكاة
    launch_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_share, 'launch', 'launch_sim.launch.py')
        )
    )

    # 2. تشغيل الملاحة (Nav2)
    launch_nav2 = TimerAction(
        period=5.0,
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(nav2_share, 'launch', 'bringup_launch.py')
                ),
                launch_arguments={
                    'map': map_file_path,
                    'use_sim_time': 'true',
                    'params_file': default_nav2_params_file # 👈 تمرير الملف الافتراضي إجبارياً
                }.items()
            )
        ]
    )

    # 3. تشغيل RViz
    start_rviz = TimerAction(
        period=8.0,
        actions=[
            Node(
                package='rviz2',
                executable='rviz2',
                name='rviz2',
                output='screen',
                arguments=['-d', rviz_config_path],
                parameters=[{'use_sim_time': True}]
            )
        ]
    )

    return LaunchDescription([
        launch_sim,
        launch_nav2,
        start_rviz
    ]) 