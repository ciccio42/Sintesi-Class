"""Chiede al service /somma di sommare due interi.

Uso: ros2 run lezione_04 client_somma 3 5
"""
import sys

import rclpy
from example_interfaces.srv import AddTwoInts
from rclpy.node import Node


class ClientSomma(Node):

    def __init__(self):
        super().__init__('client_somma')
        # TODO 1: crea il client del service 'somma', di tipo AddTwoInts

    def chiedi(self, a, b):
        """Invia la richiesta e restituisce la somma."""
        # TODO 2: attendi che il service sia disponibile
        # TODO 3: prepara la richiesta e inviala con call_async
        # TODO 4: attendi la risposta con rclpy.spin_until_future_complete
        #         e restituisci la somma
        return None


def main():
    if len(sys.argv) < 3:
        print('Uso: ros2 run lezione_04 client_somma A B')
        return
    a, b = int(sys.argv[1]), int(sys.argv[2])
    rclpy.init()
    nodo = ClientSomma()
    try:
        nodo.get_logger().info(f'{a} + {b} = {nodo.chiedi(a, b)}')
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
