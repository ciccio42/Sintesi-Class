from setuptools import find_packages, setup

package_name = 'lezione_04'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/braccio.launch.py']),
        ('share/' + package_name + '/urdf', ['urdf/braccio.urdf']),
        ('share/' + package_name + '/rviz', ['rviz/braccio.rviz']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='studente',
    maintainer_email='studente@example.com',
    description='Lezione 4: service e action',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'server_somma = lezione_04.server_somma:main',
            'client_somma = lezione_04.client_somma:main',
            'server_braccio = lezione_04.server_braccio:main',
            'client_braccio = lezione_04.client_braccio:main',
        ],
    },
)
