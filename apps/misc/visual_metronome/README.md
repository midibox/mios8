# Visual Metronome

```
Visual Metronome V0.2   (C) Tim Jefford 2013  (gomiboy99 at gmail.com)
```

based on clockbox version 1.0 (C) 2005 Thorsten Klose (tk@midibox.org)

## Changelog

updated menu to add store, recall and format functions for eeprom
added eeprom routines to store 32 presets
DIN pin assignments corrected to conform with documentation

A precompiled binary is already part of this package:

- project18f452.hex & project18f4685.hex (can be loaded into MIOS Studio)

Following tools are required to recompile the code:

- SDCC
- gputils

The details are described under

```
http://www.midibox.org/dokuwiki/application_development
```

## Configuration steps

- check the "general application settings" in main.h if changes are
  required for your hardware setup (normaly not)

- check the encoder type in main.c
  By default, the DETENTED2 type is selected

- the application can be rebuilt by typing "make" in the command shell

## Description about the most important files

- main.c: the main program with all MIOS hooks
- mclock.c: the MIDI clock handler
