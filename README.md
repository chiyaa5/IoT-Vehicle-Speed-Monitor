# Project 05: IoT Vehicle Speed Monitor

An IoT-based vehicle speed monitoring system built with **Raspberry Pi (Pico W / Pi 3/4)**, dual entry/exit sensors, and **ThingSpeak** cloud telemetry. The system measures the time taken for a vehicle to pass between two fixed points spaced $20.0\text{ cm}$ apart, computes the speed in $\text{km/h}$, and logs live readings to a ThingSpeak dashboard.

---

## Live Simulation & Demo

* **Interactive Wokwi Simulation:** [Open Live Simulation on Wokwi](https://wokwi.com/projects/YOUR_WOKWI_PROJECT_ID)
* **GitHub Pages Live Embed:** `https://YOUR_GITHUB_USERNAME.github.io/YOUR_REPO_NAME/`
* **ThingSpeak Cloud Channel:** [View Speed Telemetry Chart](https://thingspeak.com/channels/YOUR_CHANNEL_ID)

*(Update the placeholder links above with your saved Wokwi project ID, GitHub username/repository name, and ThingSpeak channel ID.)*

---

## Objective

Measure the speed of a moving vehicle using two break-beam sensors separated by a known distance ($d = 20.0\text{ cm}$):

1. Trigger timestamp $t_1$ when the vehicle passes **Sensor 1 (Entry)**.
2. Trigger timestamp $t_2$ when the vehicle passes **Sensor 2 (Exit)**.
3. Calculate elapsed time $\Delta t = t_2 - t_1$ (in seconds) and compute speed:
   $$\text{Speed (m/s)} = \frac{d}{\Delta t}, \quad \text{Speed (km/h)} = \text{Speed (m/s)} \times 3.6$$
4. Transmit the calculated speed via HTTP GET to **ThingSpeak Field 1**.

---

## Hardware vs. Wokwi Simulation Mapping

Because Wokwi does not natively simulate full Raspberry Pi Linux boards or optical IR break-beam sensors, the simulation uses a **Raspberry Pi Pico W** running MicroPython and two tactile pushbuttons that produce the exact same active-`LOW` trigger logic:

| Component Role | Physical Hardware (Lab Manual) | Wokwi Simulation Equivalent |
| :--- | :--- | :--- |
| **Microcontroller / SBC** | Raspberry Pi 3 / 4 (Python + `RPi.GPIO`) | Raspberry Pi Pico W (MicroPython + `machine`) |
| **Entry Sensor (Sensor 1)** | IR Break-Beam Sensor Module | Green Pushbutton 1 (`btn1` → `GP17`) |
| **Exit Sensor (Sensor 2)** | IR Break-Beam Sensor Module | Green Pushbutton 2 (`btn2` → `GP27`) |
| **Cloud Platform** | ThingSpeak REST API | ThingSpeak REST API (`Wokwi-GUEST` Wi-Fi) |

---

## Pin Wiring Reference

### 1. Wokwi Simulation Wiring (Raspberry Pi Pico W)

| Component Pin | Pico W Pin | Function |
| :--- | :--- | :--- |
| **Button 1 (`btn1:1.l`)** | `GP17` | Entry Sensor Trigger (`INPUT_PULLUP`) |
| **Button 1 (`btn1:2.r`)** | `GND` | Common Ground |
| **Button 2 (`btn2:1.l`)** | `GP27` | Exit Sensor Trigger (`INPUT_PULLUP`) |
| **Button 2 (`btn2:2.r`)** | `GND` | Common Ground |

### 2. Physical Hardware Wiring (Raspberry Pi 3/4)

| Sensor Pin | Raspberry Pi 3/4 Pin | Function |
| :--- | :--- | :--- |
| **IR Sensor 1 VCC** | Pin 2 (`5V`) | Power Supply |
| **IR Sensor 1 GND** | Pin 6 (`GND`) | Ground |
| **IR Sensor 1 OUT** | Pin 11 (`GPIO 17`) | Entry Signal |
| **IR Sensor 2 VCC** | Pin 4 (`5V`) | Power Supply |
| **IR Sensor 2 GND** | Pin 9 (`GND`) | Ground |
| **IR Sensor 2 OUT** | Pin 13 (`GPIO 27`) | Exit Signal |

---
## Wokwi Stimulation
https://chiyaa5.github.io/IoT-Vehicle-Speed-Monitor/

## Repository Structure

```text
├── code/
│   ├── main.py          # MicroPython script for Raspberry Pi Pico W (Wokwi)
│   └── diagram.json     # Wokwi circuit wiring and component layout
├── index.html           # GitHub Pages web wrapper embedding the live Wokwi simulation
└── README.md            # Project documentation and setup guide
```

---

## Setup & Execution Guide

### Step 1: ThingSpeak Configuration
1. Log in to [ThingSpeak](https://thingspeak.com) and create a new channel named **Vehicle Speed Monitor**.
2. Enable **Field 1** and label it `Speed (km/h)`.
3. Navigate to the **API Keys** tab and copy your **Write API Key**.

### Step 2: Run in Wokwi
1. Open the project in [Wokwi](https://wokwi.com).
2. In `main.py`, replace `YOUR_THINGSPEAK_API_KEY` with your ThingSpeak Write API Key.
3. Click the green **Play (`▶`)** button and wait for `WiFi Connected!` in the Serial Monitor.
4. Click **Button 1 (Left)** to trigger entry, then click **Button 2 (Right)** to trigger exit.
5. Observe the calculated speed (`km/h`) in the Serial Monitor and verify the plotted data point on your ThingSpeak **Field 1 Chart** (allow 15 seconds between updates per ThingSpeak's free-tier rate limit).
