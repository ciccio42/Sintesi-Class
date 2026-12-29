"""Simula il sensore di temperatura di un motore. Gia' completo: non va modificato.

La temperatura oscilla tra circa 40 e 80 gradi, con un po' di rumore.
"""
import math
import random

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Float64

PERIODO = 0.5           # secondi tra due misure
DURATA_CICLO = 20.0     # secondi per un ciclo di riscaldamento e raffreddamento


class SensoreTemperatura(Node):

    def __init__(self):
        super().__init__('sensore_temperatura')
        self.tempo = 0.0
        self.publisher = self.create_publisher(Float64, 'motore/temperatura', 10)
        self.timer = self.create_timer(PERIODO, self.misura)

    def misura(self):
        fase = 2 * math.pi * self.tempo / DURATA_CICLO
        temperatura = 60.0 - 20.0 * math.cos(fase) + random.gauss(0.0, 0.5)
        self.publisher.publish(Float64(data=temperatura))
        self.tempo += PERIODO


def main():
    rclpy.init()
    nodo = SensoreTemperatura()
    try:
        rclpy.spin(nodo)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
