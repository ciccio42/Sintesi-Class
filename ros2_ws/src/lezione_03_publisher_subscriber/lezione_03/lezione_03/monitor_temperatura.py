"""Controlla la temperatura del motore e pubblica un allarme.

Legge  /motore/temperatura (Float64)
Scrive /motore/allarme     (Bool): True se la temperatura supera la soglia
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Bool, Float64


class MonitorTemperatura(Node):

    def __init__(self):
        super().__init__('monitor_temperatura')
        self.in_allarme = False
        # TODO 1: dichiara il parametro 'soglia' con valore predefinito 70.0
        # TODO 2: crea il publisher dell'allarme (Bool, topic 'motore/allarme')
        # TODO 3: crea la subscription alla temperatura (topic 'motore/temperatura')

    def controlla(self, msg):
        # TODO 4: leggi la soglia e pubblica True se la temperatura la supera,
        #         altrimenti False
        # TODO 5: scrivi nel log solo quando lo stato cambia: un warning quando
        #         inizia l'allarme, un info quando rientra (usa self.in_allarme)
        pass


def main():
    rclpy.init()
    nodo = MonitorTemperatura()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
