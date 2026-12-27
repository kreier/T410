# T410

[![MIT license](https://img.shields.io/github/license/kreier/T410?color=brightgreen)](https://kreier.mit-license.org/)
[![Release](https://img.shields.io/github/v/release/kreier/T410?color=blue)](https://github.com/kreier/T410/releases)

Project with Raspberry Pi 1B.

<img src="https://raw.githubusercontent.com/kreier/T400/main/docs/T400lite.jpg" width='25%' align='right' alt="T400lite robot car">

## Status

This is an initial `0.1.0` snapshot documenting the hardware setup and a lightweight terminal demo. Because the Raspberry Pi 1B only has a single ARMv6 core and limited RAM, modern desktop browsers and heavy graphical stacks struggle on it. The project remains open for future lightweight, headless, or terminal-focused experiments.

## Hardware

We have a Raspberry Pi 1B from June 2012 with only the 26-pin GPIO header. On it, a 480x320 3.5" display is mounted that needs a special driver (see the Software section). It has only 2 USB 2.0 ports: one for a mouse/keyboard combo and the second for the TP-Link TL-WN725N WiFi dongle.

![Raspberry Pi with 3.5" display](RPi-T410.jpg)

## Software

Install a lightweight [Raspberry Pi OS](https://www.raspberrypi.com/software/) image (Lite/terminal recommended for the Pi 1B).

> **Note:** The setup notes below were originally written for Raspbian Buster (now end-of-life) and are kept for historical reference.

### WiFi

The TP-Link TL-WN725N WiFi dongle uses the Realtek `8188eu` chip, which previously required out-of-tree drivers on older kernels. Following [MrEngman's instructions](http://downloads.fars-robotics.net/), you would edit `/etc/wpa_supplicant/wpa_supplicant.conf`:

```sh
me@rpi:~/ $ sudo nano /etc/wpa_supplicant/wpa_supplicant.conf
```

and enter:

```text
ctrl_interface=DIR=/var/run/wpa_supplicant GROUP=netdev
update_config=1
country=GB

network={
    ssid="Your-Network-Name"
    psk="Your-Network-Password"
}
```

Check your kernel version with `uname -a`, download the matching driver from the [fars-robotics.net 8188eu archive](http://downloads.fars-robotics.net/wifi-drivers/8188eu-drivers/), then unpack and install it:

```sh
me@rpi:~/ $ tar xf 8188eu-your-kernel-version.tar.gz
me@rpi:~/ $ sudo ./install.sh
```

After reboot it should work.

### Display

For the 3.5" 480x320 display driver, see the [LCD Wiki 3.5inch RPi Display page](http://www.lcdwiki.com/3.5inch_RPi_Display).

### Mandelbrot Terminal Demo

[`software/mandelbrot.py`](https://github.com/kreier/T410/blob/main/software/mandelbrot.py) renders an ASCII Mandelbrot set directly in the terminal using only the Python standard library:

```sh
python3 software/mandelbrot.py
```

By default it renders at `60x28` characters (you can adjust `WIDTH` and `HEIGHT` to fit an `80x25` console).

## History

### Initial release 0.1.0 - 2026/12/27

Cleaned up the repository, fixed the GitHub Pages configuration and broken links, documented the Mandelbrot terminal script, and tagged `v0.1.0` as a baseline for future lightweight Pi 1B work.

### Reactivated software - 2020/11/17

Downloaded Raspberry Pi OS from scratch. The regular graphical screen would not start, and some browser tests were performed. For example, the Octane benchmark scored only 155 points.

### Initial idea - 2020/03/03

Initiated in March 2020, this robot car is powered by a Raspberry Pi 1B with a 3.5-inch 480x320 display for 80x25 characters at the terminal. It takes about 40 seconds to boot. Reactivated in November 2020.

Related project: [kreier/aisvn](https://github.com/kreier/aisvn).
