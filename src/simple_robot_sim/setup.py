from glob import glob
from setuptools import find_packages, setup

package_name = 'simple_robot_sim'
setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/config', glob('config/*')),
        ('share/' + package_name + '/worlds', glob('worlds/*.sdf')),
        ('share/' + package_name + '/models/simple_bot', glob('models/simple_bot/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Simulation workspace maintainer',
    maintainer_email='maintainer@example.com',
    description='A small ROS 2 differential-drive robot in Gazebo Harmonic.',
    license='Apache-2.0',
    entry_points={'console_scripts': ['drive_demo = simple_robot_sim.drive_demo:main']},
)
