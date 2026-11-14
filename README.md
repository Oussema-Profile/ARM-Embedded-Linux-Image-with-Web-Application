# Embedded Linux System Using Buildroot and QEMU

## Project Overview

This project focuses on configuring, building, and running a customized ARM Embedded Linux system using Buildroot and QEMU.

## Hardware Emulation

- QEMU machine: Versatile Express A9
- Architecture: ARMv7-A
- CPU: Cortex-A9
- RAM: 256 MB

## Software Environment

- Buildroot: 2025.02.10
- Linux Kernel: 6.12.27
- BusyBox
- Lighttpd
- EXT2 root filesystem

## Implemented Features

- Custom ARM Embedded Linux system.
- Linux kernel and root filesystem generation.
- QEMU ARM emulation.
- Network configuration and connectivity testing.
- Lighttpd web server.
- Custom HTML webpage.
- Host-to-guest HTTP port forwarding.
- Reproducible root filesystem overlay.

## Project Structure

- configs/: Buildroot configuration.
- overlay/: Custom root filesystem files.
- scripts/: Project scripts.

## Buildroot Configuration

The saved configuration is located in:

configs/qemu_arm_vexpress_defconfig

## Web Access

The embedded web server can be accessed from the Ubuntu host through:

http://127.0.0.1:8080

## Future Improvements

- SSH remote access using Dropbear.
- Dynamic system monitoring dashboard.
- Custom C applications.
- Sensor data simulation.
- ROS 2 integration.
