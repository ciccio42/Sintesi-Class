#!/usr/bin/env python3
"""Controlla che l'ambiente del corso sia pronto.

Uso, dentro il container:  python3 verifica_ambiente.py
"""
import os
import shutil
import subprocess
import sys

WORKSPACE = os.path.expanduser('~/ros2_ws')
PACCHETTI = [
    'demo_nodes_py', 'turtlesim', 'rviz2', 'ros_gz_sim', 'robot_localization',
    'slam_toolbox', 'nav2_bringup', 'moveit_ros_move_group',
]


def controlla_ros():
    distro = os.environ.get('ROS_DISTRO', 'non attivo')
    return distro == 'jazzy', f'ROS_DISTRO = {distro}'


def controlla_pacchetti():
    from ament_index_python.packages import get_packages_with_prefixes
    mancanti = [p for p in PACCHETTI if p not in get_packages_with_prefixes()]
    if mancanti:
        return False, 'mancano: ' + ', '.join(mancanti)
    return True, f'{len(PACCHETTI)} pacchetti trovati'


def controlla_gazebo():
    if shutil.which('gz') is None:
        return False, 'comando gz non trovato'
    uscita = subprocess.run(['gz', 'sim', '--versions'],
                            capture_output=True, text=True, timeout=30)
    versione = uscita.stdout.strip()
    return versione.startswith('8.'), f'versione {versione or "sconosciuta"}'


def controlla_display():
    uscita = subprocess.run(['xdpyinfo'], capture_output=True, timeout=10)
    display = os.environ.get('DISPLAY', 'non impostato')
    return uscita.returncode == 0, f'DISPLAY = {display}'


def controlla_scrittura():
    return os.access(WORKSPACE, os.W_OK), f'cartella {WORKSPACE}'


def controlla_messaggi():
    """Un nodo pubblica un messaggio e lo riceve da se stesso."""
    import rclpy
    from std_msgs.msg import String
    rclpy.init()
    nodo = rclpy.create_node('verifica_ambiente')
    ricevuti = []
    nodo.create_subscription(String, 'verifica', ricevuti.append, 10)
    publisher = nodo.create_publisher(String, 'verifica', 10)
    for _ in range(30):
        publisher.publish(String(data='prova'))
        rclpy.spin_once(nodo, timeout_sec=0.1)
        if ricevuti:
            break
    nodo.destroy_node()
    rclpy.shutdown()
    return bool(ricevuti), 'publisher -> subscriber'


CONTROLLI = [
    ('ROS 2 Jazzy', controlla_ros),
    ('Pacchetti ROS 2', controlla_pacchetti),
    ('Gazebo Harmonic', controlla_gazebo),
    ('Finestre grafiche', controlla_display),
    ('Scrittura dei file', controlla_scrittura),
    ('Scambio di messaggi', controlla_messaggi),
]


def main():
    tutto_ok = True
    for nome, controllo in CONTROLLI:
        try:
            ok, dettaglio = controllo()
        except Exception as errore:  # un controllo fallito non ferma gli altri
            ok, dettaglio = False, f'{type(errore).__name__}: {errore}'
        tutto_ok = tutto_ok and ok
        print(f'[{"OK" if ok else "ERRORE":^6}] {nome:<20} {dettaglio}')
    print('\nAmbiente pronto.' if tutto_ok
          else '\nCi sono errori: vedi "Problemi comuni" nel README.')
    return 0 if tutto_ok else 1


if __name__ == '__main__':
    sys.exit(main())
