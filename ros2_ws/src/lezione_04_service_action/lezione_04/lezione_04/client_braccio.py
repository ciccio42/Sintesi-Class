"""Chiede al braccio di raggiungere due angoli e mostra l'avanzamento.

Uso: ros2 run lezione_04 client_braccio 0.8 -1.2
Ctrl+C durante il movimento lo annulla.
"""
import sys

import rclpy
from corso_interfaces.action import MoveArm
from rclpy.action import ActionClient
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions


class ClientBraccio(Node):

    def __init__(self):
        super().__init__('client_braccio')
        # TODO 1: crea l'ActionClient dell'action 'muovi_braccio', di tipo MoveArm

    def mostra_feedback(self, msg):
        # TODO 2: scrivi nel log l'errore rimanente (msg.feedback.errore)
        pass

    def muovi(self, spalla, gomito):
        # TODO 3: attendi il server e invia l'obiettivo con send_goal_async,
        #         passando self.mostra_feedback come feedback_callback
        # TODO 4: attendi l'esito dell'invio; se l'obiettivo e' stato rifiutato
        #         (goal_handle.accepted e' falso), scrivilo nel log e termina
        # TODO 5: attendi il risultato con get_result_async e scrivilo nel log
        # TODO 6: se arriva KeyboardInterrupt durante l'attesa del risultato,
        #         annulla il movimento con goal_handle.cancel_goal_async
        pass


def main():
    if len(sys.argv) < 3:
        print('Uso: ros2 run lezione_04 client_braccio SPALLA GOMITO')
        return
    spalla, gomito = float(sys.argv[1]), float(sys.argv[2])
    # Con Ctrl+C ROS 2 si spegnerebbe subito: cosi' resta attivo e possiamo
    # ancora inviare l'annullamento.
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    nodo = ClientBraccio()
    try:
        nodo.muovi(spalla, gomito)
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
