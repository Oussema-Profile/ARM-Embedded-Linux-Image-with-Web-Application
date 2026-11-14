# Design and Implementation of an Embedded Linux System Using Buildroot and QEMU

## 1. Project Overview

This project focuses on configuring, building, and running a customized ARM Embedded Linux system using Buildroot and QEMU.

The system provides a virtual ARM platform with Linux, network connectivity, remote SSH access, a lightweight web server, and a real-time monitoring dashboard.

It also includes a Python-based simulated sensor system that automatically starts during system boot.

## 2. Hardware Emulation

- QEMU machine: Versatile Express A9
- Architecture: ARMv7-A
- CPU: ARM Cortex-A9
- RAM: 256 MB
- Network interface: LAN9118

## 3. Software Environment

- Host OS: Ubuntu 24.04
- Build system: Buildroot 2025.02.10
- Linux Kernel: 6.12.27
- Boot and initialization: BusyBox init
- Web server: Lighttpd 1.4.81
- Remote access: Dropbear SSH
- Programming language: Python 3.12
- Root filesystem: EXT2

## 4. Implemented Features

### Embedded Linux Platform
- Customized ARM Embedded Linux system.
- Linux kernel and root filesystem generation using Buildroot.
- ARM platform emulation using QEMU.
- Network configuration and connectivity testing.
- Persistent root filesystem customization through an overlay.

### Web Server and Monitoring Dashboard
- Lighttpd web server configuration.
- Modern responsive HTML/CSS/JavaScript dashboard.
- Dynamic CPU utilization monitoring.
- Memory usage monitoring.
- System uptime monitoring.
- Platform information display.
- Automatic dashboard updates.

### Simulated Sensor Monitoring
- Python-based sensor simulation.
- Temperature, distance, and battery-level generation.
- Dynamic JSON data generation.
- Automatic sensor data updates.
- Explicit identification of simulated sensor readings.
- Automatic simulator startup through a custom BusyBox initialization script.

**Note:** Sensor readings are simulated. No physical sensors are connected.

### Remote Access and Networking
- Dropbear SSH server configuration.
- Remote access to the ARM guest from Ubuntu.
- HTTP and SSH port forwarding.
- CGI-based system monitoring endpoint.
- JSON endpoint for sensor data.

### Development Tools
- Git version control.
- Buildroot configuration management.
- Shell scripting and Python development.
- Linux system administration and debugging.

## 5. Project Structure

```text
project/
├── README.md
├── configs/
│   └── qemu_arm_vexpress_defconfig
├── overlay/
│   ├── etc/
│   │   ├── lighttpd/
│   │   │   ├── modules.conf
│   │   │   └── conf.d/
│   │   │       └── cgi.conf
│   │   └── init.d/
│   │       └── S99sensor-simulator
│   ├── usr/
│   │   └── bin/
│   │       └── sensor_simulator.py
│   └── var/
│       └── www/
│           ├── index.html
│           └── cgi-bin/
│               └── status.sh
└── scripts/
```

## 6. Buildroot Configuration

The saved Buildroot configuration is located in:

`configs/qemu_arm_vexpress_defconfig`

The custom root filesystem overlay is located in:

`overlay/`

The overlay includes the web interface, Lighttpd configuration, CGI monitoring script, Python sensor simulator, and automatic startup service.

**Note:** The absolute overlay path in the saved configuration must be adapted when building the project on another machine.

## 7. Network Access

### Web Dashboard

`http://127.0.0.1:8080`

### System Monitoring CGI

`http://127.0.0.1:8080/cgi-bin/status.sh`

### Simulated Sensor Data

`http://127.0.0.1:8080/sensors.json`

### SSH Remote Access

`ssh -p 2222 root@127.0.0.1`

### Port Forwarding

- Host TCP 8080 → Guest TCP 80 (HTTP)
- Host TCP 2222 → Guest TCP 22 (SSH)

## 8. Verification and Testing

The following operations have been successfully tested:

- ARM architecture verification using `uname -m`.
- Linux kernel and hostname verification.
- Memory and filesystem inspection.
- Network interface configuration.
- Connectivity testing with the QEMU gateway.
- Lighttpd service execution.
- HTTP access from the Ubuntu host.
- Dynamic CGI system monitoring.
- JSON sensor data generation.
- Python simulator execution.
- Automatic simulator startup after system reboot.
- Continuous simulated sensor data updates.
- SSH remote connection from Ubuntu.
- Dashboard functionality after rebuilding and rebooting.

## 9. Future Improvements

- Sensor data transmission between the ARM guest and Ubuntu host.
- Integration with physical sensors.
- Custom C applications for embedded systems.
- ROS 2 integration.
- Advanced monitoring and data visualization.
