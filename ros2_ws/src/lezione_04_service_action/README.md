# Lezione 4 - ROS 2: service e action

**Durata:** 1 h di teoria, 2 h di pratica

**Alla fine saprai:**
- scrivere server e client di un service;
- scrivere un'action con feedback, risultato e annullamento;
- scegliere tra topic, service e action.

## Richiamo

| | Topic | Service | Action |
|---|---|---|---|
| Schema | flusso continuo | domanda e risposta | obiettivo, feedback, risultato |
| Durata | sempre attivo | breve | anche lunga |
| Annullabile | - | no | sì |
| Esempio | temperatura di un motore | fermare un nastro | muovere un braccio |

## Preparazione

Nel container, da `~/ros2_ws`:
```bash
colcon build --symlink-install --packages-up-to lezione_04
source install/setup.bash
```
Vengono compilati due pacchetti:
- `corso_interfaces`: definisce l'action `MoveArm`. È già completo.
- `lezione_04`: contiene i nodi da completare, in `lezione_04/lezione_04/`.

## Parte A - Add two ints (service)

1. Osserva il tipo del service. Sopra `---` c'è la richiesta, sotto la risposta:
   ```bash
   ros2 interface show example_interfaces/srv/AddTwoInts
   ```
2. Completa `server_somma.py`, avvialo e provalo **senza** client:
   ```bash
   ros2 run lezione_04 server_somma
   ros2 service call /somma example_interfaces/srv/AddTwoInts "{a: 3, b: 5}"   # altro terminale
   ```
3. Completa `client_somma.py`:
   ```bash
   ros2 run lezione_04 client_somma 3 5
   ```

Risultato atteso: `3 + 5 = 8`

**Prova:** ferma il server e lancia il client. Che cosa succede? E quando riavvii il server?

## Parte B - Muovere un braccio (action)

Il braccio simulato ha due giunti, `spalla` (limite ±1.57 rad) e `gomito` (limite ±2.0 rad), e si muove al massimo a 0.5 rad/s.

1. Osserva l'action, divisa in obiettivo, risultato e feedback:
   ```bash
   ros2 interface show corso_interfaces/action/MoveArm
   ```
2. Leggi `server_braccio.py`: i metodi `passo` e `risultato` sono già pronti. Completa i `TODO`.
3. Avvia il server con RViz e prova l'action **senza** client:
   ```bash
   ros2 launch lezione_04 braccio.launch.py
   ros2 action send_goal --feedback /muovi_braccio corso_interfaces/action/MoveArm "{spalla: 0.8, gomito: -1.2}"   # altro terminale
   ```
   Il braccio deve muoversi in RViz e l'errore deve scendere verso zero. Dopo una modifica al server, ferma il launch con `Ctrl+C` e rilancialo.
4. Completa `client_braccio.py` e verifica i tre casi:

| Caso | Comando | Risultato atteso |
|---|---|---|
| Obiettivo valido | `ros2 run lezione_04 client_braccio 0.8 -1.2` | feedback decrescente, poi successo |
| Fuori dai limiti | `ros2 run lezione_04 client_braccio 3.0 0.0` | obiettivo rifiutato, il braccio resta fermo |
| Annullamento | `ros2 run lezione_04 client_braccio -1.5 1.5`, poi `Ctrl+C` | il braccio si ferma a metà |

## Sfida (facoltativa)

Scrivi un client che fa eseguire al braccio una sequenza di tre pose, inviando ogni obiettivo solo dopo il successo del precedente.

## Domande

1. Per ciascun caso scegli topic, service o action, e spiega perché: leggere un laser, azzerare un contatore, raggiungere una stanza, accendere una luce.
2. Perché il server usa un `MultiThreadedExecutor`? Prova a sostituire `rclpy.spin(nodo, executor=MultiThreadedExecutor())` con `rclpy.spin(nodo)` e annulla un movimento.
3. Il server rifiuta gli angoli fuori dai limiti. Perché conviene fare questo controllo nel server e non solo nel client?

## Problemi comuni

| Problema | Causa probabile |
|---|---|
| `No module named 'corso_interfaces'` | manca `source install/setup.bash` dopo la compilazione |
| Il client resta in attesa | il server non è attivo, o il nome è diverso: `ros2 service list`, `ros2 action list` |
| `Goal finished with status: ABORTED` | in `esegui` c'è ancora `goal_handle.abort()` |
| Ogni nuovo obiettivo viene rifiutato | `self.occupato` non torna falso: controlla di non aver tolto il blocco `finally` |
