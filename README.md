# HOLLOW

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## About Hollow

Hollow is an innovative AI-powered accessibility solution designed specifically for hand-amputated individuals to interact with Windows operating systems. By leveraging computer vision and voice recognition technologies, Hollow transforms how users with upper limb differences can control their computers efficiently and independently.

> **Note:** Hollow was developed as a personal project and is now being released as open source. There are no plans for continued development, but the community is welcome to fork and extend this project.

## Key Features

- **Voice Command Interface**: Control your Windows system through intuitive voice commands
- **Computer Vision Integration**: Camera-based interaction that reduces the need for physical input devices
- **Adaptive Learning**: Customizes to individual user needs and preferences over time
- **Low Latency Processing**: Designed for real-time response with minimal delay
- **Privacy-Focused**: Processes data locally to maintain user privacy and security

## Getting Started

### Prerequisites

- Windows 10/11 OS
- Webcam
- Microphone
- Python 3.8+
- CUDA-compatible GPU (recommended for optimal performance)

### Installation

1. Clone the repository:
   ```
   git clone https://github.com/Its-BB/HOLLOW.git
   ```

2. Navigate to the project directory:
   ```
   cd HOLLOW
   ```

3. Install required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the setup script:
   ```
   python main.py
   ```

### Usage

1. Launch Hollow:
   ```
   python main.py
   ```

2. Complete the initial calibration process when prompted
3. Use voice commands to navigate and control your system
4. Refer to the documentation for a full list of available commands

## Command Examples

- "Open Chrome"
- "Select file"
- "Scroll down"
- "Click here"
- "Type message"

## Technical Architecture

Hollow combines several technologies to create a seamless experience:

- **Voice Recognition Engine**: Processes and interprets spoken commands
- **Computer Vision Module**: Tracks user movements and gaze for pointer control
- **Action Translator**: Converts recognized commands into Windows system actions
- **Adaptive Learning System**: Improves accuracy based on user interactions

## Open Source Status

This project was created as a personal exploration into accessibility technology. I've decided to make it open source to allow others to learn from, modify, or expand upon this work. While I won't be actively developing Hollow further, I hope it serves as a foundation or inspiration for similar accessibility tools.

## Contributing

Although this project isn't under active development, forks and derivative works are encouraged. Feel free to:
- Fork the repository
- Adapt the code for your needs
- Create new features
- Share your improvements with the community

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

As this is now an open source project without active development:
- Issues may be created for discussion purposes
- No active support is provided by the original developer
- Community members are encouraged to help each other