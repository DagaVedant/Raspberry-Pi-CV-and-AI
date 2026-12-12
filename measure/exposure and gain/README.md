# Exposure and Gain

I changed how long the camera collects light and how much it amplifies the signal, and compared the pictures.

## How It Works

- The program turns off automatic exposure.
- Exposure is how long the sensor collects light for each picture.
- Gain is how much the signal from the sensor is multiplied.
- It writes both settings and the brightness on the picture.

## Result

The only lamp was two monitors showing a white screen.

| Exposure | Gain | Brightness |
|---|---|---|
| 5 ms | 1 | 2 |
| 30 ms | 1 | 14 |
| 10 ms | 4 | 16 |
| 30 ms | 8 | 61 |

![5 ms at gain 1, almost black](images/5ms-gain1.png)

![30 ms at gain 1, dim](images/30ms-gain1.png)

![10 ms at gain 4, dim](images/10ms-gain4.png)

![30 ms at gain 8, the book and cup clearly visible](images/30ms-gain8.png)

## How to Run

On the Pi, from the repo folder. First the camera server must be running, see the main README.
Then:

```bash
pip install -r requirements.txt
python3 "measure/exposure and gain/code/main.py"
```
