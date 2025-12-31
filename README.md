# About the Project

A compact, Raspberry Pi powered system for real-time object recognition with live overlays.

## Project Structure

```
Horus-eye-Pi/
│
├── Horus-eye-Pi/                   # Core code
│   ├── __init__.py
│   └── test_led.py         # Placeholder for functions (students implement)
│
├── tests/                      # Unit tests
│   ├── __init__.py
│   └── test_led_t/
│       ├── __init__.py
│       └── test_test_led.py # unit tests for school_study
│
├── run_test.sh          # Script to run all tests
├── setup.py
└── README.md
```

## Quick Start
Prerequisites: Raspberry Pi 4 (4–8 GB), camera (CSI or USB), Raspberry Pi OS.
- Clone the repo and install dependencies.
- Download a small TensorFlow Lite model and labels.
- Activate the ENV
```
source /home/aq/installations/python_envs/pi_env/bin/activate
```
- Run the app: `python3 main.py`
### To run the web server
```
flask --app flask_server_app.py --debug run
```

## What it does
- Real-time object detection (5–15 FPS on a Pi 4)
- Overlays bounding boxes and class labels on the live video
- Simple UI: Start, Pause, Stop, Capture, Settings
- Configurable model, resolution, and overlay options
- Snapshot capture with optional metadata logging

## Architecture (high level)
- Camera thread captures frames
- Inference thread runs a TFLite model
- UI thread renders the video + overlays and handles controls
- Config stored in YAML; logs written to disk

## Features
- Lightweight ML model (quantized, small footprint)
- Adjustable camera resolution and frame rate
- Optional confidence scores on overlays
- Persistent settings across reboots
- Basic error handling and graceful shutdown

## License
MIT
