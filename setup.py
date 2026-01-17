from setuptools import find_packages, setup

package_name = 'turtle_drawer'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='muskan_kk',
    maintainer_email='muskan_kk@todo.todo',
    description='Turtle shape drawer',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': ['draw_square_node=turtle_drawer.draw_square:main'
        ],
    },
)
