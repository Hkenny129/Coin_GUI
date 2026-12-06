# Coin_GUI

> *Your documentation is a direct reflection of your software, so hold it to the same standards.*

A Kivy touchscreen GUI for a **two-directional Hong Kong dollar (HKD) coin ↔ banknote conversion machine** — feed it banknotes and it dispenses coins, feed it coins and it dispenses banknotes.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-2.0%2B-1ABC9C?logo=kivy&logoColor=white)](https://kivy.org/)
[![Raspberry Pi](https://img.shields.io/badge/platform-Raspberry%20Pi-A22147?logo=raspberrypi&logoColor=white)](https://www.raspberrypi.org/)

![The machine's touchscreen running the GUI, with a user selecting a payout combination](docs/machine-touchscreen.jpg)

## 🌟 Highlights

- **Two-directional exchange** — banknotes → coins *and* coins → banknotes in one session
- **Smart payout combos** — *Banknote first* and *Coin first* auto-assignment algorithms, plus manual `+/-` fine-tuning
- **Live machine stock** — inventory is shown on screen and persisted to `money_storage.json` after every transaction
- **Runs on the real machine** — sensors count input live, stepper motors and the banknote dispenser pay out on confirm; comment out five hardware call sites to demo it on a desktop
- **Real hardware integration** — IR coin sensors, stepper-motor dispensers and an Arduino banknote recycler, wired up by default, with every GPIO pin and serial message documented below

## ℹ️ Overview

This repository contains the software for our CL13 Group 07 final-year project at HKU SPACE Community College: a machine that lets people swap coins for banknotes and banknotes for coins, the way Hong Kong's coin collection vans and smart coin exchangers do — but in both directions, at a touchscreen.

The GUI is built with [Kivy](https://kivy.org/) and runs on a Raspberry Pi 4 attached to a touchscreen. It walks the user through inputting money, chooses an optimal payout combination, drives the dispenser hardware, and keeps the machine's stock up to date. A small set of companion modules handles the hardware layer (GPIO sensors and motors, Arduino serial links) and optional web services (a Flask JSON API and a FastAPI inventory endpoint).

### How it works

1. The user taps **Start exchange** and inputs coins and/or banknotes — on the real machine the IR sensors and bill reader count them automatically, in desktop mode the on-screen buttons simulate them.
2. The GUI shows exactly what was inputted and enables **Next**.
3. The payout screen proposes a combination that sums to the inputted amount — *Banknote first* or *Coin first* — leaving **Unassigned amount: $0** before **Confirm** can be pressed.
4. On **Confirm** the chosen notes and coins are dispensed, `money_storage.json` is rewritten with the new stock, and the thank-you screen appears.

## 🚀 Usage

*Show off what your software looks like in action!*

```bash
python gui/main.py
```

**1. Home** — start an exchange or inspect the machine's current stock.

![Home page of the program](docs/gui-home.jpg)

**2. Input** — money inputted is tallied per denomination (shown live from the sensors on the real machine), then press *Next*.

![Input money page showing $80 inputted](docs/gui-input.jpg)

**3. Payout** — the auto-assigned combination must cover the *Unassigned amount* completely; adjust it with the `+/-` buttons, then press *Confirm*.

![Output page showing the assigned payout combination](docs/gui-output.jpg)

**4. Stock** — after every payout the remaining inventory is shown and saved to `money_storage.json`.

![Current money stock page](docs/gui-stock.jpg)

**Example:** insert four $10 coins → the input screen shows `$40` → *Next* → press *Banknote first* (two $20 notes) or adjust the denominations manually until *Unassigned amount* reaches `$0` → *Confirm* → two $20 notes are dispensed and the stock file is rewritten.

## ⬇️ Installation

**Requirements:** Python 3.10+ (Windows, macOS or Raspberry Pi OS), Kivy 2.0 or newer.

```bash
git clone https://github.com/Hkenny129/Coin_GUI.git
cd Coin_GUI
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install kivy pyserial gpiozero flask fastapi uvicorn requests
python gui/main.py
```

**Always run from the repository root** — image paths (`assets/...`) and `money_storage.json` resolve relative to the current working directory.

`kivy`, `gpiozero` and `pyserial` are required at startup — the GUI imports the hardware modules as soon as it launches. `flask`, `fastapi`, `uvicorn` and `requests` are only for the optional services below.

### ⚙️ Hardware mode (default)

`gui/main.py` ships with the **hardware code enabled**, so the program drives the real machine:

- `on_start` creates a `CoinCounter` and polls the IR sensors every 0.1 s, so coins and banknotes are counted live (`update_screen_two_by_sensor` → `moneyPlus*`),
- *Confirm* dispenses the chosen combo with `dispense_banknotes(...)` and `run_coin_motors(...)` and rewrites the stock file,
- *Cancel* returns the inputted money through the same dispenser calls, and `moneyClear()` resets the sensors.

> 💡 Automatic banknote detection uses a `Colour_sensor` module (`check_for_bill` / `latest_bill`) that is **not part of this repository**. The import is guarded: without the module the app still starts and coin counting works, but `detected_bill` stays `None`, so banknotes are only counted via the on-screen `+1` buttons. Drop the module alongside `gui/main.py` (it lives on the machine) to enable the bill reader.

To run **without any hardware** (desktop / demo), comment these out again:

1. The imports at the top (`stepper`, `banknote_motor_output`, `coin_counter`).
2. The sensor hooks (`on_start`, `on_stop`, `update_screen_two_by_sensor`), `self.coin_counter.reset()` in `moneyClear()` and the two dispenser calls in `output_desired_combo()` / `output_original_combo()`.

The `+1 / -1` buttons then simulate inserted money.

## 🔧 Hardware

![Complete coin hardware: acrylic ramp, storage tubes, IR sensors and stepper motors](docs/hardware-coins.jpg)

![Banknote storage and dispensing module with belt drive](docs/hardware-banknotes.jpg)

### IR coin sensors (Raspberry Pi, `gpiozero`)

`gui/coin_counter.py` (used by the GUI) and `gui/IRsensor.py` (standalone script) use BCM numbering with internal pull-ups (idle HIGH, coin → LOW), 10 ms debounce and a 50 ms anti-double-count cooldown; a coin is counted when it leaves the sensor.

| Coin | BCM GPIO |
|------|----------|
| $1   | 17       |
| $2   | 18       |
| $5   | 27       |
| $10  | 22       |

### Coin stepper motors (Raspberry Pi, `gui/stepper.py`)

Four 4-phase stepper motors (28BYJ-48 on ULN2003 driver boards), driven with an 8-step half-step sequence, **512 steps per coin**, 0.8 ms per step:

| Coin | IN1 | IN2 | IN3 | IN4 (BCM GPIO) |
|------|-----|-----|-----|----------------|
| $10  | 5   | 6   | 9   | 10             |
| $1   | 23  | 24  | 25  | 8              |
| $5   | 7   | 16  | 12  | 20             |
| $2   | 21  | 19  | 26  | 13             |

Call signature: `run_coin_motors(count_10, count_1, count_5, count_2)`.

### USB serial devices

| Function           | Device node    | Baud | Module                        |
|--------------------|----------------|------|-------------------------------|
| Banknote dispenser | `/dev/ttyACM0` | 9600 | `gui/banknote_motor_output.py` |
| Coin MCU (test)    | `/dev/ttyUSB0` | 9600 | `gui/read_arduino.py`          |

## 📡 Serial protocol

### Banknote dispenser — `dispense_banknotes(count10, count20, count50, count100, count500, count1000)`

* **Host → MCU:** one line, plain CSV of bill counts in $10 / $20 / $50 / $100 / $500 / $1000 order:

  ```text
  3,1,1,0,0,0
  ```

  (three $10 bills, one $20, one $50, none of the others, terminated by `\n`)
* **MCU → host:** `DONE` on success, `ERROR` on failure.
* The host waits up to `40 s × max(counts)` for `DONE`; an all-zero command returns immediately without touching the serial line.

### Coin MCU test harness — `read_arduino.py`

* **Host → MCU:** `1\n` (press Enter in the script to send).
* **MCU → host:** `DONE` when the step sequence finishes.

## 💾 money_storage.json

Persistent machine stock at the repository root. It is reloaded on every screen refresh and rewritten by `output_desired_combo()` after a payout:

```json
{
    "coins_1": 10,
    "coins_2": 10,
    "coins_5": 10,
    "coins_10": 5,
    "notes_10": 66,
    "notes_20": 15,
    "notes_50": 15,
    "notes_100": 90,
    "notes_500": 10,
    "notes_1000": 10
}
```

## 🌐 Optional services

| Service                   | Run                                | Endpoint                                                   |
|---------------------------|------------------------------------|------------------------------------------------------------|
| `gui/rpi_api.py` (Flask)  | `python gui/rpi_api.py`            | `GET` / `POST /api/json/<filename>` on port **5000**       |
| `gui/main1.py` (FastAPI)  | `cd gui && uvicorn main1:app`      | `GET /inventory`, `POST /update`                           |
| `gui/sender.py`           | `python gui/sender.py`             | sample payload POSTed to `http://127.0.0.1:8000/...`       |

Both services use absolute paths from the original Raspberry Pi deployment (`BASE_DIR = /home/pkpd/Desktop/Coin_GUI`, `cash_inventory.json` alongside it); adjust `BASE_DIR` / `JSON_PATH` for your machine.

## 🗂 Repository layout

```
Coin_GUI/
├── gui/                            # Python application code
│   ├── main.py                     # Kivy GUI (entry point)
│   ├── coin_counter.py             # CoinCounter class – IR coin sensors (gpiozero)
│   ├── IRsensor.py                 # Standalone IR coin-counting script
│   ├── stepper.py                  # Coin stepper-motor driver (gpiozero)
│   ├── banknote_motor_output.py    # Banknote dispenser over USB serial
│   ├── read_arduino.py             # Interactive serial test harness for the coin MCU
│   ├── rpi_api.py                  # Flask REST API for money_storage.json
│   ├── main1.py                    # FastAPI inventory service
│   └── sender.py                   # Sample POST to a Django backend
├── assets/                         # Background image + HKD coin/banknote images
├── docs/                           # Screenshots and photos used by this README
├── money_storage.json              # Persistent machine stock (read/written by the GUI)
├── Coin_GUI.code-workspace         # VS Code workspace
├── README.md
└── .gitignore
```

## 💭 Feedback and Contributing

Found a bug or have an idea? Please [open an issue](https://github.com/Hkenny129/Coin_GUI/issues). Pull requests are welcome — this project was built for learning, and we would love to hear how you use it.
