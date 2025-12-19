import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction, RegisterEventHandler
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import Command
from launch.event_handlers import OnProcessStart
from launch_ros.actions import Node

def generate_launch_description():
    package_name = 'my_bot'

    # 1. تشغيل RSP (لكن هذه المرة الوقت حقيقي وليس محاكاة)
    rsp = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(
                get_package_share_directory(package_name),
                'launch',
                'rsp.launch.py'
            )
        ]),
        launch_arguments={
            'use_sim_time': 'false', # 🔴 هام: الوقت حقيقي
            'use_ros2_control': 'true'
        }.items()
    )

    # 2. إعدادات التحكم (نفس الملف الذي عدلناه)
    robot_description = Command(['ros2 param get --hide-type /robot_state_publisher robot_description'])
    controller_params_file = os.path.join(get_package_share_directory(package_name),'config','my_controllers.yaml')

    # 3. مدير التحكم (Controller Manager)
    # في المحاكاة كان Gazebo يشغله، هنا يجب أن نشغله بأنفسنا
    controller_manager = Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[{'robot_description': robot_description},
                    controller_params_file],
        remappings=[
            ('/diff_cont/cmd_vel_unstamped', '/cmd_vel') # ربط مباشر اختياري
        ]
    )

    # 4. تشغيل المتحكمات (Spawners)
    # نستخدم TimerAction لضمان تشغيل المدير أولاً
    delayed_controller_manager = TimerAction(period=3.0, actions=[controller_manager])

    diff_drive_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['diff_cont'],
    )

    delayed_diff_drive_spawner = RegisterEventHandler(
        event_handler=OnProcessStart(
            target_action=controller_manager,
            on_start=[diff_drive_spawner],
        )
    )

    joint_broad_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_broad'],
    )

    delayed_joint_broad_spawner = RegisterEventHandler(
        event_handler=OnProcessStart(
            target_action=controller_manager,
            on_start=[joint_broad_spawner],
        )
    )

    # 5. تشغيل الليدار الحقيقي (RPLidar كمثال)
    # (ملاحظة: هذا يتطلب تثبيت حزمة sllidar_ros2)
    # lidar_node = Node(
    #     package='sllidar_ros2',
    #     executable='sllidar_node',
    #     name='sllidar_node',
    #     parameters=[{'channel_type': 'serial',
    #                  'serial_port': '/dev/ttyUSB0', 
    #                  'serial_baudrate': 115200,
    #                  'frame_id': 'laser_frame',
    #                  'inverted': false,
    #                  'angle_compensate': true}],
    #     output='screen'
    # )

    # القائمة النهائية
    return LaunchDescription([
        rsp,
        delayed_controller_manager,
        delayed_diff_drive_spawner,
        delayed_joint_broad_spawner,
        # lidar_node,   <-- فعّله عندما توصل الليدار
    ]) 