# Digital Twin e Robotica Intelligente

Esercizi e materiale pratico del corso *Digital Twin e Robotica Intelligente: verso una replica intelligente del mondo reale* (progetto SINTESI, 60 ore).

## Avvio rapido

Servono Docker e un terminale Linux (su Windows: WSL 2 con Ubuntu). La guida completa è nella [lezione 2](ros2_ws/src/lezione_02_ambiente/).

```bash
git clone https://github.com/ciccio42/Sintesi-Class.git
cd Sintesi-Class
./docker/avvia.sh
```

Il primo avvio scarica diversi GB. Si apre un terminale in `~/ros2_ws`, che è la cartella `ros2_ws` di questo repo: i file si modificano con l'editor del proprio computer e si eseguono nel container.

| Operazione | Comando | Dove |
|---|---|---|
| Aprire un altro terminale | `./docker/avvia.sh` | computer |
| Compilare i pacchetti | `colcon build --symlink-install` | container, in `~/ros2_ws` |
| Attivare i pacchetti compilati | `source install/setup.bash` | container, in `~/ros2_ws` |
| Fermare l'ambiente | `./docker/ferma.sh` | computer |

L'ambiente contiene ROS 2 Jazzy, Gazebo Harmonic, Nav2 e MoveIt 2 e copre le lezioni 2-14.

## Struttura

```
Sintesi-Class/
├── docker/                              ambiente del corso
└── ros2_ws/                             workspace ROS 2
    ├── src/
    │   ├── lezione_03_publisher_subscriber/
    │   │   ├── README.md                guida all'esercizio
    │   │   └── lezione_03/              pacchetto ROS 2 con i sorgenti
    │   └── ...
    └── build/  install/  log/           creati da colcon, esclusi da git
```

Per aggiungere un esercizio basta copiare la sua cartella in `ros2_ws/src/` e ricompilare.

## Lezioni

| N. | Lezione | Teoria (h) | Pratica (h) | Materiale |
|---|---|---|---|---|
| 1 | Introduzione a Digital Twin & Intelligent Robotics | 3 | - | solo teoria |
| 2 | [ROS 2: introduzione e preparazione dell'ambiente](ros2_ws/src/lezione_02_ambiente/) | 1 | 2 | pronta |
| 3 | [ROS 2: publisher e subscriber](ros2_ws/src/lezione_03_publisher_subscriber/) | 1 | 2 | pronta |
| 4 | [ROS 2: service e action](ros2_ws/src/lezione_04_service_action/) | 1 | 2 | pronta |
| 5 | Robot Description: URDF, TF2, RViz e Gazebo | 1 | 2 | in preparazione |
| 6 | Caso applicativo: cella robotizzata con nastro trasportatore | 0,5 | 2,5 | in preparazione |
| 7 | Sensor fusion: sensori, rumore e filtro di Kalman | 1,5 | 1,5 | in preparazione |
| 8 | Sensor fusion in ROS 2 | 0,5 | 2,5 | in preparazione |
| 9 | SLAM: localizzazione e mapping | 1 | 2 | in preparazione |
| 10 | Nav2: introduzione | 1 | 2 | in preparazione |
| 11 | Nav2: missioni, ostacoli e taratura | 0,5 | 2,5 | in preparazione |
| 12 | Caso applicativo: robot mobile per la logistica | 0,5 | 2,5 | in preparazione |
| 13 | MoveIt 2: robot antropomorfi e pianificazione del movimento | 1,5 | 1,5 | in preparazione |
| 14 | Caso applicativo: pick&place con ostacolo | 0,5 | 2,5 | in preparazione |
| 15 | NVIDIA Isaac Sim: introduzione | 1 | 2 | in preparazione |
| 16 | Caso applicativo: walking humanoid | 0,5 | 2,5 | in preparazione |
| 17 | Physical AI: AI-data driven control policies | 2 | 1 | in preparazione |
| 18 | Caso applicativo: braccio che apre un cassetto con una policy appresa | 0,5 | 2,5 | in preparazione |
| 19 | Digital Twin: dati, monitoraggio, previsione | 1 | 2 | in preparazione |
| 20 | Norme, sicurezza, etica e laboratorio di progetto | 1,5 | 1,5 | in preparazione |
| | **Totale** | **21** | **39** | |

## Come lavorare agli esercizi

1. Leggi il `README.md` della lezione.
2. Completa i punti `TODO` nel codice del pacchetto.
3. Compila, esegui e confronta il risultato con quello atteso nel README.
4. Rispondi alle domande finali.
