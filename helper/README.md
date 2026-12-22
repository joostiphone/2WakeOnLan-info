# Helper for a Raspberry Pi

*[Nederlands](#hulpprogramma-voor-een-raspberry-pi)*

A small program for a Raspberry Pi or another Linux computer that is always
on. 2WakeOnLan asks it to wake your devices, so that you can also do that away
from home. It needs Python 3 and systemd; Raspberry Pi OS has both.

You can also let the app sign in with SSH. Then you do not need this program.

## Installing

```sh
mkdir 2wakeonlan-helper && cd 2wakeonlan-helper
curl -fsSLO https://raw.githubusercontent.com/joostiphone/2WakeOnLan-info/main/helper/wakehelper.py
curl -fsSLO https://raw.githubusercontent.com/joostiphone/2WakeOnLan-info/main/helper/install.sh
sudo sh install.sh
```

At the end you see an address and a token. In the app, go to Settings →
Raspberry Pi Helper and enter them.

## Away from home

Use a VPN such as Tailscale on both the Raspberry Pi and your iPhone or iPad,
and enter the VPN address of the Raspberry Pi in the app. **Do not forward the
port on your router:** the connection has no encryption of its own.

## Removing

```sh
sudo sh install.sh --remove
```

# Hulpprogramma voor een Raspberry Pi

Een klein programma voor een Raspberry Pi of een andere Linux-computer die
altijd aanstaat. 2WakeOnLan vraagt het om je apparaten te wekken, zodat dat ook
buitenshuis kan. Het heeft Python 3 en systemd nodig; die zitten in Raspberry
Pi OS.

Je kunt de app ook laten inloggen met SSH. Dan heb je dit programma niet nodig.

## Installeren

```sh
mkdir 2wakeonlan-helper && cd 2wakeonlan-helper
curl -fsSLO https://raw.githubusercontent.com/joostiphone/2WakeOnLan-info/main/helper/wakehelper.py
curl -fsSLO https://raw.githubusercontent.com/joostiphone/2WakeOnLan-info/main/helper/install.sh
sudo sh install.sh
```

Aan het eind zie je een adres en een token. Vul die in de app in bij
Instellingen → Raspberry Pi met hulpprogramma.

## Buitenshuis

Gebruik een VPN zoals Tailscale op de Raspberry Pi én op je iPhone of iPad, en
vul in de app het VPN-adres van de Raspberry Pi in. **Zet de poort niet open op
je router:** de verbinding heeft zelf geen versleuteling.

## Verwijderen

```sh
sudo sh install.sh --remove
```
