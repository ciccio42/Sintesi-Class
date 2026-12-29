"""Pubblica "Hello World: N" sul topic /saluti una volta al secondo."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class Talker(Node):

    def __init__(self):
        super().__init__('talker')
        self.contatore = 0
        # TODO 1: crea un publisher di messaggi String sul topic 'saluti' (coda di 10)
        # TODO 2: crea un timer che chiami self.pubblica ogni secondo

    def pubblica(self):
        # TODO 3: crea un messaggio String con testo "Hello World: <contatore>",
        #         pubblicalo, scrivilo nel log e incrementa il contatore
        pass


def main():
    rclpy.init()
    nodo = Talker()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
