# Lezione 2 - ROS 2: introduzione e preparazione dell'ambiente

**Durata:** 1 h di teoria, 2 h di pratica

**Alla fine saprai:**
- avviare l'ambiente del corso e aprire più terminali;
- osservare un sistema ROS 2 in funzione dalla riga di comando;
- creare e compilare un pacchetto.

## Parte 1 - Avviare l'ambiente

Usiamo Docker: un container con ROS 2 già installato, uguale per tutti.

1. **Installa Docker.**
   - *Windows:* installa WSL 2 con Ubuntu (`wsl --install` da PowerShell), poi Docker Desktop, e in *Settings > Resources > WSL integration* abilita la tua distribuzione Ubuntu. Tutti i comandi successivi vanno dati nel terminale Ubuntu.
   - *Linux:* installa [Docker Engine](https://docs.docker.com/engine/install/) con il plugin Compose e aggiungi il tuo utente al gruppo `docker`.
2. **Scarica il materiale e avvia:**
   ```bash
   git clone https://github.com/ciccio42/Sintesi-Class.git
   cd Sintesi-Class
   ./docker/avvia.sh
   ```
   Il primo avvio scarica diversi GB: fallo prima della lezione, se puoi.
3. **Verifica.** Il prompt ora è `studente@...:~/ros2_ws$`: sei dentro il container.
   ```bash
   python3 src/lezione_02_ambiente/verifica_ambiente.py
   ```
   Tutte le righe devono riportare `OK`.

Per aprire un secondo terminale, esegui di nuovo `./docker/avvia.sh` da un nuovo terminale del computer.

## Parte 2 - Osservare due nodi che comunicano

Terminale 1:
```bash
ros2 run demo_nodes_py talker
```
Terminale 2:
```bash
ros2 run demo_nodes_py listener
```

Mentre sono attivi, da un terzo terminale:

| Comando | Cosa mostra |
|---|---|
| `ros2 node list` | i nodi attivi |
| `ros2 topic list -t` | i topic e il tipo dei messaggi |
| `ros2 topic echo /chatter` | i messaggi in arrivo |
| `ros2 topic hz /chatter` | la frequenza di pubblicazione |
| `ros2 interface show std_msgs/msg/String` | la struttura del messaggio |

**Prova:** ferma il talker con `Ctrl+C`. Che cosa fa il listener? E se riavvii il talker?

## Parte 3 - Guidare una tartaruga

Terminale 1:
```bash
ros2 run turtlesim turtlesim_node
```
Terminale 2 (tieni il cursore su questo terminale e usa le frecce):
```bash
ros2 run turtlesim turtle_teleop_key
```

1. Trova il topic che comanda la tartaruga e il tipo dei suoi messaggi.
2. Leggi la posizione della tartaruga da `/turtle1/pose` mentre la muovi.
3. Falla girare in cerchio senza usare la tastiera:
   ```bash
   ros2 topic pub -r 1 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0}, angular: {z: 1.0}}"
   ```
4. Cambia i valori per ottenere un cerchio di raggio doppio.
5. Apri `rqt_graph` e disegna su carta nodi e topic.

## Parte 4 - Il tuo primo pacchetto

```bash
cd ~/ros2_ws/src/lezione_02_ambiente
ros2 pkg create --build-type ament_python --license Apache-2.0 --node-name ciao mio_primo_pacchetto
cd ~/ros2_ws
colcon build --symlink-install --packages-select mio_primo_pacchetto
source install/setup.bash
ros2 run mio_primo_pacchetto ciao
```

Risultato atteso: `Hi from mio_primo_pacchetto.`

Ora modifica il messaggio in `mio_primo_pacchetto/mio_primo_pacchetto/ciao.py` ed esegui di nuovo l'ultimo comando. Grazie a `--symlink-install`, per cambiare il codice Python non serve ricompilare.

Osserva i file creati:

| File | A cosa serve |
|---|---|
| `package.xml` | nome, versione e dipendenze |
| `setup.py` | installazione ed elenco dei nodi eseguibili (`entry_points`) |
| `mio_primo_pacchetto/` | il codice Python |

## Domande

1. Il talker conosce il listener? Quale informazione devono avere in comune per comunicare?
2. Perché dopo la prima compilazione serve `source install/setup.bash`?
3. In un Digital Twin, quale ruolo potrebbero avere i topic?

## Problemi comuni

| Problema | Soluzione |
|---|---|
| `permission denied` su `docker.sock` | `sudo usermod -aG docker $USER`, poi esci e rientra nella sessione |
| `docker: command not found` in WSL | abilita l'integrazione WSL in Docker Desktop |
| Errore su "Finestre grafiche" in Windows | aggiorna con `wsl --update`, poi `wsl --shutdown`, e riapri Ubuntu |
| Errore su "Finestre grafiche" in Linux | installa `xhost` (pacchetto `x11-xserver-utils`), poi `./docker/ferma.sh` e `./docker/avvia.sh` |
| `Package '...' not found` | esegui `source install/setup.bash` da `~/ros2_ws` |

Il container non è stato provato su macOS: chi usa un Mac lo segnali al docente prima della lezione.
