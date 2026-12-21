# display_din_sr_pin

This application prints the DIN SR and pin number on the LCD

It can be used to determine the pin numbers to which buttons or encoders
are connected

The pin number is print on screen and print on the MIOS terminal

A precompiled binary is already part of this package:

- project.hex (can be loaded into MIOS Studio)

Following tools are required to recompile the code:

- SDCC
- gputils

The details are described under

```
http://www.midibox.org/dokuwiki/application_development
```

## Required hardware

- one MBHP_CORE module
- up to 4 DINX4 modules for up to 128 digital inputs

Optional hardware:

- 2x16 LCD
