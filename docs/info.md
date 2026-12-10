<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the name of the image must contain ONLY letters, numbers, underscores, and periods.

-->

## How it works

El sistema controla un estacionamiento de 8 espacios (`0` a `8` vehículos) mediante pulsadores y reloj:

- **Entrada (`uio_in[0]`, BTN0) y salida (`uio_in[1]`, BTN1):** Incrementa o decrementa en `1` la cantidad de vehículos ocupados sin exceder `8` ni bajar de `0`. Si ambos se activan al mismo tiempo, el contador no cambia.
- **Reinicio (`uio_in[2]`, BTN2):** Restablece a `0` los espacios ocupados y a `8` los disponibles.
- **Indicadores (`uo_out[7:0]` y `uio_out`):** Enciende progresivamente `uo_out[0]` hasta `uo_out[7]` según los espacios ocupados y expone `ocupados` (`uio_out[3:0]`) y `disponibles` (`uio_out[7:4]`).

## How to test

El testbench en `test/test.py` verifica el estado inicial (`00 08`), el límite inferior en `0`, el incremento hasta `8` sin desbordar, la pulsación simultánea de entrada y salida, el decremento y el reinicio con `BTN2`.

## External hardware

Pulsadores de entrada, salida y reinicio, junto con 8 LEDs indicadores y displays de 7 segmentos.

