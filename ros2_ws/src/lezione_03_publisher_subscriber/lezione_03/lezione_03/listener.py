"""Riceve i messaggi dal topic /saluti e li scrive nel log."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String


class Listener(Node):

    def __init__(self):
        super().__init__('listener')
        # TODO 1: crea una subscription al topic 'saluti' che chiami self.ricevi

    def ricevi(self, msg):
        # TODO 2: scrivi nel log il testo ricevuto, nella forma: Ho ricevuto: "..."
        pass


def main():
    rclpy.init()
    nodo = Listener()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
