# ain64_din128_dout128 V2.1

This application demonstrates, how to configure MIOS in order to handle with
up to 64 pots, 128 buttons and 128 LEDs

It can be used as a template for own applications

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

Optional hardware:

- up to 4 DINX4 modules for up to 128 digital inputs
- up to 4 DOUTX4 modules for up to 128 digital outputs
- up to 2 AINX4 modules for up to 64 pots
- 2x16 LCD

## Configuration steps

- check the "general application settings" in main.h if changes are
  required for your hardware setup (e.g., if no AINX4 multiplexers
  are connected to the core)

- the application can be rebuilt by typing "make" in the command shell

- Hint: unused analog inputs must be tied to ground, otherwise
  the core will transmit a lot of random CC events

  See also http://www.ucapps.de/mbhp/auaimbctg.pdf
