# Lezione 3 - ROS 2: publisher e subscriber

**Durata:** 1 h di teoria, 2 h di pratica

**Alla fine saprai:**
- scrivere un nodo che pubblica e uno che riceve messaggi;
- usare timer, callback e parametri;
- costruire un primo monitoraggio di un sensore.

## Richiamo

```
 [talker] --- String ---> /saluti --- String ---> [listener]
```

Il **publisher** invia messaggi su un topic; il **subscriber** esegue una funzione (*callback*) a ogni messaggio ricevuto. I due nodi non si conoscono: condividono solo il nome del topic e il tipo del messaggio.

| Operazione | Istruzione |
|---|---|
| Creare un publisher | `self.create_publisher(Tipo, 'topic', 10)` |
| Creare una subscription | `self.create_subscription(Tipo, 'topic', self.callback, 10)` |
| Creare un timer | `self.create_timer(secondi, self.callback)` |
| Scrivere nel log | `self.get_logger().info('testo')` |

## Preparazione

Nel container, da `~/ros2_ws`:
```bash
colcon build --symlink-install --packages-select lezione_03
source install/setup.bash
```
I file da completare sono in `lezione_03/lezione_03/`. Il codice di partenza si avvia già, ma non fa nulla.

## Parte A - Hello World

1. Completa i `TODO` in `talker.py` e provalo:
   ```bash
   ros2 run lezione_03 talker
   ```
2. **Prima** di scrivere il listener, controlla da un altro terminale che i messaggi arrivino:
   ```bash
   ros2 topic echo /saluti
   ```
3. Completa i `TODO` in `listener.py` e avvialo:
   ```bash
   ros2 run lezione_03 listener
   ```

Risultato atteso nel listener:
```
[INFO] [...] [listener]: Ho ricevuto: "Hello World: 5"
[INFO] [...] [listener]: Ho ricevuto: "Hello World: 6"
```

**Prova:** avvia due listener insieme. I messaggi si dividono tra i due o arrivano a entrambi?

## Parte B - Monitorare un motore

`sensore_temperatura.py` è già completo e simula la temperatura di un motore, che oscilla tra circa 40 e 80 °C.

1. Avvia il sensore e osserva i dati:
   ```bash
   ros2 run lezione_03 sensore_temperatura
   ros2 topic echo /motore/temperatura     # in un altro terminale
   ```
2. Completa i `TODO` in `monitor_temperatura.py`. Per i parametri:
   ```python
   self.declare_parameter('nome', valore)
   self.get_parameter('nome').value
   ```
3. Avvia il monitor e controlla l'allarme:
   ```bash
   ros2 run lezione_03 monitor_temperatura
   ros2 topic echo /motore/allarme         # in un altro terminale
   ```
4. Cambia la soglia mentre il nodo è in funzione:
   ```bash
   ros2 param set /monitor_temperatura soglia 50.0
   ```

Risultato atteso: un solo messaggio all'inizio e uno alla fine di ogni surriscaldamento, non uno per misura.
```
[WARN] [...] [monitor_temperatura]: Allarme: 70.8 gradi, soglia 70.0
[INFO] [...] [monitor_temperatura]: Rientrato: 69.1 gradi
```
A volte l'allarme scatta e rientra più volte di seguito vicino alla soglia: è l'effetto del rumore, e la sfida qui sotto lo risolve.

## Sfida (facoltativa)

Aggiungi un'**isteresi**: l'allarme scatta sopra la soglia, ma rientra solo quando la temperatura scende di 3 °C sotto la soglia.

## Domande

1. Che cosa succede se il listener si aspetta `Float64` sul topic `/saluti`? Provalo e guarda `ros2 topic info /saluti --verbose`.
2. Il monitor legge un sensore e segnala un problema. Che cosa gli manca per essere un Digital Twin?

## Problemi comuni

| Problema | Causa probabile |
|---|---|
| Il listener non riceve nulla | nome del topic diverso: controlla con `ros2 topic list` |
| `The 'data' field must be of type 'str'` | il contatore va convertito in testo, ad esempio con una f-string |
| `ros2 param set` dà errore con `50` | la soglia è un numero decimale: scrivi `50.0` |
