# AI Coding Agent Instructions for Horus-eye-Pi

## Overview
Horus-eye-Pi is a Raspberry Pi-powered system for real-time object recognition with live overlays. The project is designed to be lightweight and modular, leveraging TensorFlow Lite for inference and a simple UI for user interaction.

## Project Structure
- **Core Code**: Located in `horus-eye-Pi/`, this directory contains the main application logic, including modules for networking, camera control, and web server functionality.
- **Tests**: Unit tests are organized under the `tests/` directory. Use `run_test.sh` to execute all tests.
- **Help Files**: The `help_files/` directory includes utility scripts like `api_rest_http.py` and `api_coin.py`.
- **Data and Output**: The `data/` directory stores input files, while `output/` is used for generated results.

## Key Workflows
### Running the Application
1. Ensure all dependencies are installed (see `setup.py`).
2. Start the application by running:
   ```bash
   python3 main.py
   ```

### Testing
- Run all tests using the provided script:
  ```bash
  ./run_test.sh
  ```

### Debugging
- Use `test_cam.py` and `test_led.py` for hardware-specific debugging.
- Logs are written to disk for post-mortem analysis.

## Conventions and Patterns
- **Threading**: The application uses a multi-threaded architecture:
  - Camera thread for frame capture
  - Inference thread for running the TensorFlow Lite model
  - UI thread for rendering and controls
- **Configuration**: Settings are stored in YAML files for easy modification.
- **Error Handling**: Basic error handling is implemented to ensure graceful shutdowns.

## Integration Points
- **TensorFlow Lite**: Ensure the model and labels are downloaded and placed in the appropriate directory.
- **Networking**: The `socket_server.py` and `web_server.py` modules handle communication between components.
- **Hardware**: The project is optimized for Raspberry Pi 4 with a connected camera.

## External Dependencies
- TensorFlow Lite
- PyYAML (for configuration management)
- Flask (for web server functionality)

## Examples
### Adding a New Test
1. Create a new test file in the `tests/` directory.
2. Follow the naming convention: `test_<module_name>.py`.
3. Use the `unittest` framework for consistency.

### Modifying the Web Server
- Update `web_server.py` for changes to the API.
- Ensure compatibility with `web_client.py`.

---

For further details, refer to the [README.md](../README.md).