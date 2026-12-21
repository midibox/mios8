<!-- HEADER 3 MIDIbox CV V2 -->

# MIDIbox CV V2

### Created 2012..14

MIDIbox CV V2 is the successor of [MIDIbox CV V1](midibox_cv_v1.html) with focus on digital, high-resolution modulation of CV outputs and an enhanced control surface.

This project is currently under development, please follow the progress <a href="https://forum.midibox.org/t/midibox-cv-v2-concept/16126" target="_blank">in this forum article</a> and feel free to contribute with your ideas!

Here a video which has been created with an early prototype:
<div><iframe width="560" height="315" src="https://www.youtube.com/embed/utr23hp2nRM" frameborder="0" allowfullscreen></iframe></div>

Below you will find some preliminary informations:

## Concept

<h3 class="left"> * Key features</h3>

- Running on a [MBHP_CORE_LPC17](mbhp_core_lpc17.html) (legacy) or [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module (recommended, PCBs are available at <a href="https://modularaddict.com//core-stm32f4-pcb-midibox" target="_blank">Modular Addict</a>)
- MIDI messages received and sent over multiple (traditional) MIDI IN/OUT ports, USB-MIDI and [OSC (Ethernet)](midibox_osc.html)
- limited to 8 CV output channels maximum
- Up to 64 gate outputs, which can also be used as drum triggers (with configurable pulse width).
- DIN Sync interface with Start/Stop and 7 Clock Outputs (clock dividers are configurable individually)
- Various modulation and sequencing functions (see separate list below)
- Control Surface with graphical LCD support (see separate list below)
- Remote Control via Lemur, running under iOS
- Patches stored on SD Card

<h3 class="left"> * Available functions for each CV channel</h3>

- typically 12bit outputs with common MBHP based AOUT modules. Internally working with 16bit
- Volt/Octave (positive and negative) and Herz/Volt characteristic
- configurable slew rate to "smooth" the output curve (e.g. if controlled only by 7bit CCs)
- selectable MIDI port (USB/MIDI/OSC), can also listen to multiple ports
- selectable MIDI channel and keyboard range (if it listens to MIDI notes)
- can listen to MIDI Note, Velocity, Aftertouch, CC, NRPN (14bit), PitchBender (14bit)
- Portamento, Glide, Glissando
- Octave Transpose, Semitone Transpose, Finetune, Pitch Range for incoming PitchBender events in MIDI Note mode.
- Legato, SusKey (fingered portamento)
- Poly chain mode to combine multiple CV for controlling multiple VCOs
- Arpeggiator with Up/Down/Up&Down, Random, etc. modes. Options: Sort, Sync, Oneshot, Constant Arp Cycle rate, Easy&Expert play, Speed and Gatelength.
- 303-like Bassline Sequencer with up to 32 steps and 8 sequences. Supports also Glide and Accent
- 2 LFOs with Amplitude, Rate, Delay, Phase and predefined modulation targets CV output, LFO2/1 Amplitude, LFO2/1 Rate, ENV1/2 Rate.\
  Various waveforms such as Sine, Saw, Pulse, Random, Positive Sine/Saw/Pulse, etc.
  Works in "slow" (0.008..44 Hz) and "fast" mode (up to 440 Hz). Supports also Key Sync, MIDI Clock Sync and Oneshot
- 1 simple ENV with Amplitude, Delay, Attack, Decay, Sustain, Release and predefined modulation targets CV output, LFO2/1 Amplitude, LFO2/1 Rate,\
  Supports Linear and Exponential curve.\
  Works in "slow" and "fast" mode. Supports also Key Sync, MIDI Clock Sync and Oneshot.
- 1 multi-stage ENV with Amplitude, Offset, Rate, 16 steps with selectable loop and sustain step and predefined modulation targets CV output, LFO2/1 Amplitude, LFO2/1 Rate.\
  Supports Linear and Exponential curve.\
  Works in "slow" and "fast" mode. Supports also Key Sync, MIDI Clock Sync and Oneshot.
- 4 Modulation Matrices with two sources (incl. constant values), two destination paths (invertable), and operations such as +, -, multiply, XOR, OR, AND, MIN, MAX, &lt;, &gt;, Equal, Sample&Hold

<h3 class="left"> * Control Surface functions</h3>

- a "Standard Control Surface" (SCS), compatible to various other MIDIbox projects, which gives (a cumbersome) access to all parameters.
- the display used for the SCS can either be a 2x20 character LCD (CLCD), or a 128x64 graphical LCD. The graphical LCD will also print a scope!
- support for 4 OLEDs which are used as scopes! CV channels can be assigned to the scope displays individually. Selectable oversampling rate and trigger level.
- all parameters are also bidirectionally accessible via NRPN, this is demonstrated by a sophisticated Lemur template, running on an iPad. A PC/Mac based solution (e.g. based on Ctrlr) is feasible as well
- user configurable buttons (up to 32)
- user configurable rotary encoders (up to 16)
- optional LED rings for encoders

<h3 class="left"> * Additional features:</h3>

- MIDI Router with 16 nodes
- MIDI Monitor for all ports

## Planned/Requested Features

- support for up to 8 fast scanned analog inputs at J5A and J5B which can be used in the modulation matrix for modulation operations (note LPC17 will only provide 6 inputs, since J5B.A6 and A7 are used for MIDI3)
- 8 sync inputs for all CV channels
- a clock sync input which will then be transfered into the divided (or multiplied) clock outputs
- force-to-scale with selectable keys (no predefined scales)
- patch morphing

## Hardware

<h3 class="left"> * Core Module</h3>

The brain of MIDIbox CV V2 is one of following core modules:
- [MBHP_CORE_LPC17](mbhp_core_lpc17.html): supported due to legacy reasons
- [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html): recommended, PCBs are available at <a href="https://modularaddict.com//core-stm32f4-pcb-midibox" target="_blank">Modular Addict</a>. Less expensive, and runs ca. 25% faster than LPC17

<h3 class="left"> * SD Card</h3>

MIDIbox CV V2 stores patches and configuration data on a SD Card. For MBHP_CORE_LPC17 it will be required to build an [adapter](mbhp_sdcard.html), the MBHP_CORE_STM32F4 has an on-board SD Card slot!
<h3 class="left"> * CV Outputs</h3>

Following MBHP based modules are recommended:
- [MBHP_AOUT](mbhp_aout.html): was the first AOUT module, and is still popular, although the two MAX525 makes it expensive.
- [MBHP_AOUT_NG](https://www.midibox.org/dokuwiki/aout_ng): the preferred AOUT module, which uses the TLV5630, and also provides a bipolar option for +/- 5V

<h3 class="left"> * CV Gates</h3>

The 8 CV channels have dedicated CV outputs which can be assigned to a shift register of a [MBHP_DOUT module](mbhp_dout.html). By default, they are assigned to the first shift register in the SRIO chain, but the assignment can be changed in the DEFAULT.CV2 file which is stored on SD Card.

Note that the gates are assigned from the left to the right output pin, accordingly:
- Gate of CV1 is available at the D7 output
- Gate of CV2 is available at the D6 output
- Gate of CV3 is available at the D5 output
- Gate of CV4 is available at the D4 output
- Gate of CV5 is available at the D3 output
- Gate of CV6 is available at the D2 output
- Gate of CV7 is available at the D1 output
- Gate of CV8 is available at the D0 output

*TODO: add interconnection diagram.*

In addition, it will be possible to assign up to 7 additional shift registers for gate outputs which are unrelated to the CV channels. Note values, channel and port are free assignable, and it's also possible to specify a pulse lenght for the case that the outputs should be used as drum triggers.

The gates are switching between 0V and 5V level, and should be protected with a serial 220 Ohm resistor (already part of the MBHP_DOUT module)
<h3 class="left"> * DIN Sync outputs</h3>

Another [MBHP_DOUT](mbhp_dout.html) based shift register can be assigned to DIN Sync outputs:
- D7 outputs a Start/Stop signal
- D6..D0 output clock #1..#7 with individually configurable clock dividers

The signals are switching between 0V and 5V level, and should be protected with a serial 220 Ohm resistor (already part of the MBHP_DOUT module)

*TODO: add interconnection diagram.*
<h3 class="left"> * Sync inputs</h3>

Not implemented yet... they will require a dedicated assignment of a [MBHP_DIN](mbhp_din.html) based shift register.

The inputs have to be protected against too low/high voltage ranges with diodes against ground and 5V.

*TODO: add interconnection diagram.*
<h3 class="left"> * CV inputs and potentiometers</h3>

Not implemented yet... they will require a dedicated assignment of a [MBHP_AINSER8](mbhp_ainser8.html) based analog input.

The inputs have to be protected against too low/high voltage ranges with diodes against ground and 5V.

*TODO: add interconnection diagram.*
<h3 class="left"> * SCS</h3>

The optional Standard Control Surface (SCS) allows to edit some (but not all) configuration values without the need of a computer.
<div><img src="midibox_cv/midibox_cv2_scs.jpg" width="550" height="227"></div>

A **detented** rotary encoder and 6 buttons are directly connected to J10 of the core module to control the menu system:\
[Schematic of the Standard Control Surface](midibox_ng/mbng_scs.pdf)\
In addition a 2x20 LCD or a 128x64 graphical LCD is required.

The [MIDIO128](midio128.html) and [MIDIbox NG](midibox_ng.html) project use the same control surface, which means that users who built a MIDIO128 or MBNG can upload the MIDIbox CV firmware and control it with their existing hardware, and vice versa!
<h3 class="left"> * Scope displays</h3>

Up to 4 SSD1306 based "scope displays" can be connected to display CV output waveforms with a selectable oversampling rate and trigger level:
<div><img src="midibox_cv/midibox_cv2_scopes.jpg" width="550" height="289" alt="Up to 4 SSD1306 based &quot;scope displays&quot; can be connected to display CV output waveforms with a selectable..."></div>

Interconnection diagrams:
- **MBHP_CORE_LPC17:** [mbhp_lcd_ssd1306_alt_port\_\_lpc17.pdf](mbhp/mbhp_lcd_ssd1306_alt_port__lpc17.pdf) (connections to J5A and J28)
- **MBHP_CORE_STM32F4:** [mbhp_lcd_ssd1306_alt_port\_\_stm32f4.pdf](mbhp/mbhp_lcd_ssd1306_alt_port__stm32f4.pdf) (connections to J10B)

**Note:** certain PCB breakout boards for this OLED have a different pinning, please check the datasheet! *TODO: document at least one alternative connection diagram for different pinning!*
<h3 class="left"> * Dedicated Buttons</h3>

Up to 32 free assignable button functions are available. The buttons have to be connected to a [MBHP_DIN](mbhp_din.html) module, and can be assigned to functions in the DEFAULT.CV2 file.
<div><img src="midibox_cv/midibox_cv2_userbuttons.jpg" width="550" height="410"></div>

<h3 class="left"> * Rotary Encoders and LED Rings</h3>

Up to 32 free assignable rotary encoder functions with support for LED rings are available. The encoders have to be connected to a [MBHP_DIN](mbhp_din.html) module, the LED rings to four shift registers of a [MBHP_DOUT](mbhp_dout.html) module.
<div><img src="midibox_cv/midibox_cv2_lre8x2.jpg" width="550" height="137"></div>

A complete frontpanel PCB with encoders, LED rings, DIN and DOUT shift registers has been created by Fairlightiii and is documented at <a href="https://www.midibox.org/dokuwiki/doku.php?id=mb-lre8x2cs_pcb" target="_blank">this page</a>. Up to two LRE8x2 are supported by the firmware.
<h3 class="left"> * iPad + Lemur</h3>

The Lemur based control surface gives you full remote access to MIDIbox CV V2! I used it during the development phase, and maintain it frequently (to test new features), therefore it's the reference for full parameter access. If you don't own an iPad yet, you could buy it second-hand via <a href="https://www.ebay.de" target="_blank">Ebay</a>; even an iPad of the first generation (search for iPad1) will work with a sufficient performance!

Lemur is available in the <a href="https://apps.apple.com/de/app/lemur/id6739544164" target="_blank">App Store</a>, and it's definitely worth the money. Especially due to the scripting capabilities I was able to create sophisticated control panels which communicate via NRPN parameters (= 14bit value range) bidirectionally! Means: the parameters used by MIDIbox CV V2 are in sync with the panels!
<div><img src="midibox_cv/v2_mockup/mbcv_mockup1_3.png" width="550"></div>

The .jzml file for Lemur is part of the installation package, and can be found in the lemur/ directory.
<h3 class="left"> * Frontpanel PCBs</h3>

Currently under discussion, see the <a href="https://forum.midibox.org/t/midibox-cv-v2-concept/16126" target="_blank">forum thread</a> for further details.

<!-- FOOTER -->
