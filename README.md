# Embedded Linux System Using Buildroot and QEMU

## 1. Project Overview

This project focuses on configuring, building, and running a customized ARM Embedded Linux system using Buildroot and QEMU.

## 2. Hardware Emulation

- QEMU machine: Versatile Express A9
- Architecture: ARMv7-A
- CPU: Cortex-A9
- RAM: 256 MB

## 3. Software Environment

- Host OS: Ubuntu 24.04
- Buildroot: 2025.02.10
- Linux Kernel: 6.12.27
- BusyBox
- Lighttpd
- Dropbear SSH
- EXT2 root filesystem

## 4. Implemented Features

- Customized ARM Embedded Linux system.
- Linux kernel and root filesystem generation.
- QEMU ARM emulation.
- Network configuration and connectivity testing.
- Lighttpd web server.
- Custom HTML webpage.
- Persistent root filesystem overlay.
- SSH remote access using Dropbear.
- Root authentication.
- Host-to-guest HTTP port forwarding.
- Host-to-guest SSH port forwarding.
- Git version control.

## 5. Project Structure

- configs/: Saved Buildroot configuration.
- overlay/: Custom root filesystem files.
- scripts/: Project scripts.

## 6. Buildroot Configuration

The saved configuration is located in:

configs/qemu_arm_vexpress_defconfig

The root filesystem overlay is located in:

overlay/

Note: The overlay path in the saved configuration must be adapted
when building the project on another machine.

## 7. Network Access

HTTP access from Ubuntu:

http://127.0.0.1:8080

SSH access from Ubuntu:

ssh -p 2222 root@127.0.0.1

Port forwarding:
- Host TCP 8080 -> Guest TCP 80
- Host TCP 2222 -> Guest TCP 22

## 8. Verification

The following operations have been successfully tested:

- ARM architecture verification using uname -m.
- Linux hostname verification.
- Memory and filesystem inspection.
- Network connectivity testing.
- Lighttpd webpage access.
- HTTP access from the Ubuntu host.
- SSH remote connection from Ubuntu.
- Persistent webpage verification after rebuilding.

## 9. Future Improvements

- Dynamic system monitoring dashboard.
- Custom C applications.
- Simulated sensor data.
- Sensor data transmission.
- ROS 2 integration.
