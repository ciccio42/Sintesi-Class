"""Service /somma: riceve due interi e restituisce la somma."""
import rclpy
from example_interfaces.srv import AddTwoInts
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class ServerSomma(Node):

    def __init__(self):
        super().__init__('server_somma')
        # TODO 1: crea il service 'somma', di tipo AddTwoInts, gestito da self.somma

    def somma(self, richiesta, risposta):
        # TODO 2: calcola risposta.sum da richiesta.a e richiesta.b e scrivi nel log
        return risposta


def main():
    rclpy.init()
    nodo = ServerSomma()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
