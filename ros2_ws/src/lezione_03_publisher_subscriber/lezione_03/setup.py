from setuptools import find_packages, setup

package_name = 'lezione_03'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='studente',
    maintainer_email='studente@example.com',
    description='Lezione 3: publisher e subscriber',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'talker = lezione_03.talker:main',
            'listener = lezione_03.listener:main',
            'sensore_temperatura = lezione_03.sensore_temperatura:main',
            'monitor_temperatura = lezione_03.monitor_temperatura:main',
        ],
    },
)
