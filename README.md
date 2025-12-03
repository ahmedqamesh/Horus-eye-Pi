# Horus-eye-Pi

A compact, Raspberry Pi powered system for real-time object recognition with live overlays.

## Quick Start
Prerequisites: Raspberry Pi 4 (4–8 GB), camera (CSI or USB), Raspberry Pi OS.
- Clone the repo and install dependencies.
- Download a small TensorFlow Lite model and labels.
- Run the app: `python3 main.py`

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
