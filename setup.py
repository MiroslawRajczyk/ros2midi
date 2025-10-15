from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'ros2midi'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/midi_teleop.launch.py']),
        ('lib/' + package_name, ['scripts/midi_teleop']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Miroslaw',
    maintainer_email='user@example.com',
    description='ROS2 node for converting MIDI input to cmd_vel commands',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        ],
    },
)