"""Action /muovi_braccio: porta un braccio simulato a due giunti agli angoli richiesti."""
import time

import rclpy
from corso_interfaces.action import MoveArm
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import ExternalShutdownException, MultiThreadedExecutor
from rclpy.node import Node
from sensor_msgs.msg import JointState

PERIODO = 0.05              # secondi tra due passi del movimento
VELOCITA = 0.5              # velocita' massima dei giunti, rad/s
TOLLERANZA = 0.001          # errore accettato, rad
LIMITI = {'spalla': 1.57, 'gomito': 2.0}    # angolo massimo nei due versi, rad


class ServerBraccio(Node):

    def __init__(self):
        super().__init__('server_braccio')
        self.angoli = {'spalla': 0.0, 'gomito': 0.0}
        self.occupato = False
        # Il gruppo "reentrant" permette di ricevere un annullamento e di
        # pubblicare i giunti mentre il movimento e' in corso.
        gruppo = ReentrantCallbackGroup()
        self.publisher = self.create_publisher(JointState, 'joint_states', 10)
        self.timer = self.create_timer(PERIODO, self.pubblica_giunti, callback_group=gruppo)
        self.server = ActionServer(
            self, MoveArm, 'muovi_braccio',
            execute_callback=self.esegui,
            goal_callback=self.valuta_obiettivo,
            cancel_callback=self.valuta_annullamento,
            callback_group=gruppo)

    def pubblica_giunti(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = list(self.angoli)
        msg.position = list(self.angoli.values())
        self.publisher.publish(msg)

    def valuta_obiettivo(self, obiettivo):
        """Accetta l'obiettivo solo se il braccio e' libero e gli angoli sono validi."""
        # TODO 1: rifiuta l'obiettivo (GoalResponse.REJECT) se self.occupato e' vero
        #         o se un angolo supera i LIMITI, in un verso o nell'altro
        self.occupato = True
        return GoalResponse.ACCEPT

    def valuta_annullamento(self, _goal_handle):
        return CancelResponse.ACCEPT

    def passo(self, obiettivi):
        """Avvicina i giunti agli obiettivi di un passo; restituisce l'errore rimasto."""
        massimo = VELOCITA * PERIODO
        for giunto, obiettivo in obiettivi.items():
            differenza = obiettivo - self.angoli[giunto]
            self.angoli[giunto] += max(-massimo, min(massimo, differenza))
        return max(abs(obiettivi[g] - self.angoli[g]) for g in obiettivi)

    def risultato(self, successo):
        return MoveArm.Result(successo=successo, **self.angoli)

    def esegui(self, goal_handle):
        """Esegue il movimento, inviando il feedback a ogni passo."""
        obiettivi = {'spalla': goal_handle.request.spalla,
                     'gomito': goal_handle.request.gomito}
        self.get_logger().info(f'Nuovo obiettivo: {obiettivi}')
        try:
            # TODO 2: ripeti finche' l'errore non e' minore di TOLLERANZA:
            #   a. se goal_handle.is_cancel_requested, chiama goal_handle.canceled()
            #      e restituisci self.risultato(False)
            #   b. fai un passo con self.passo(obiettivi)
            #   c. pubblica l'errore con goal_handle.publish_feedback(...)
            #   d. attendi con time.sleep(PERIODO)
            # TODO 3: alla fine chiama goal_handle.succeed() e restituisci
            #         self.risultato(True), al posto delle due righe seguenti
            goal_handle.abort()
            return self.risultato(False)
        finally:
            self.occupato = False


def main():
    rclpy.init()
    nodo = ServerBraccio()
    try:
        rclpy.spin(nodo, executor=MultiThreadedExecutor())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        nodo.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
