<!-- HEADER 3 MIDIbox Hardware Platform -->

# The MIDIbox Hardware Platform

<div><img class="full" src="mbhp/mbhp.jpg" alt="" width="499" height="300"></div>

The MIDIbox Hardware Platform (MBHP) is the result of my work on MIDI controllers over many years. It brings down every design to one standardized environment with reusable and exchangeable modules.\
Well, this method is nothing new, did you ever see the inner life of an old television, or a HIFI system, or a computer, or - of course - a modular synthesizer system? All are consisting of smaller or larger units, which interact over dedicated interfaces. This way of thinking, which simplifies the understanding of complex technical applications, is also promoted by the MBHP.

The focus of the platform:
- well defined and documented modules
- small, uncomplicated circuits, realizable on PCBs and prototype boards
- core modules based on [PIC](mbhp_core.html) microcontrollers, or on ready-made evaluation boards for [LPC17](mbhp_core_lpc17.html) and [STM32F4](mbhp_core_stm32f4.html)
- different applications for different configurations
- open for future extensions by other hobbyists
- programming examples and tutorials for [MIOS8](mios8_c.html) and [MIOS32](mios32_c.html), sources in the <a href="https://github.com/midibox" target="_blank">GitHub repositories</a>
- **NON-COMMERCIAL!**

## Available MBHP Modules

All official MBHP modules are listed in the **Hardware** menu at the top of each page (on small screens behind the **Menu** button). Here an overview:

- **Core modules:** [MBHP_CORE](mbhp_core.html) (PIC, MIOS8), [MBHP_CORE_LPC17](mbhp_core_lpc17.html) and [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) (MIOS32)
- **MIDI and communication:** [MBHP_MIDI_IO](mbhp_midi_io.html), [MBHP_USB_GM5](mbhp_usb_gm5.html), [MBHP_IIC_MIDI](mbhp_iic_midi.html), [MBHP_LINE_DRIVER](mbhp_line_driver.html)
- **Buttons, LEDs, pots and faders:** [MBHP_DIN](mbhp_din.html), [MBHP_DOUT](mbhp_dout.html), [MBHP_DIO_MATRIX](mbhp_dio_matrix.html), [MBHP_AIN](mbhp_ain.html), [MBHP_AINSER64](mbhp_ainser64.html), [MBHP_AINSER8](mbhp_ainser8.html), [MBHP_MF_NG](mbhp_mf_ng.html) (motorfaders)
- **Display and storage:** [MBHP_LCD](mbhp_lcd.html), [MBHP_BANKSTICK](mbhp_bankstick.html), [MBHP_SDCARD](mbhp_sdcard.html)
- **Sound and CV:** [MBHP_SID](mbhp_sid.html), [MBHP_OPL3](mbhp_opl3.html), [MBHP_I2S](mbhp_i2s.html), [MBHP_AOUT](mbhp_aout.html), [MBHP_AOUT_LC](mbhp_aout_lc.html), <a href="https://www.midibox.org/dokuwiki/aout_ng" target="_blank">MBHP_AOUT_NG</a> (Wiki)

Modules which are not developed anymore can be found at the [expired modules](mbhp_expired.html) page.

## Where to start

If you are searching for the most flexible solution to build a MIDI Controller, have a look at the [MIDIbox NG](midibox_ng.html) project, which supports almost all MBHP modules! For new projects a [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module is recommended.

Questions are welcome in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>, and many more informations can be found in the <a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a>.

## Example Applications

Here are some example diagrams of MIDI applications which can be realized with MBHP.

### MIOS32 based (STM32F4 and LPC17)

<table width="100%" border="0" cellspacing="5" cellpadding="0">
  <tr>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Project</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Modules</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midio128.html">MIDIO128_V3</a></td>
    <td class="TABCOLOR2"><a href="midio128/midio128_v3_interconnections.png">Diagram</a></td>
    <td class="TABCOLOR2">More advanced version of MIDIO128 which adds USB and OSC support</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox_seq.html">MIDIbox SEQ V4</a></td>
    <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v4_interconnections.pdf">Diagram</a> (PDF)</td>
    <td class="TABCOLOR2">A MIDI sequencer for the STM32 and LPC17</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox_seq_lite.html">MIDIbox SEQ V4 Lite</a></td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">A compact variant of MIDIbox SEQ V4 for live performances</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox_kb.html">MIDIbox KB</a></td>
    <td class="TABCOLOR2"><a href="midibox_kb/midibox_kb_fatar_df_61_interconnections.pdf">Diagram</a> (PDF)</td>
    <td class="TABCOLOR2">A keyboard controller with MIDI, USB-MIDI and Ethernet interface</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox_ng.html">MIDIbox NG</a></td>
    <td class="TABCOLOR2">-</td>
    <td class="TABCOLOR2">The "next generation" MIDI controller which supports almost all MBHP modules</td>
  </tr>
</table>

### MIOS8 based (PIC)

Note that some of these diagrams still show the old PIC16F designs, please check also the [MIOS](mios.html) Introduction page!

<table width="100%" border="0" cellspacing="5" cellpadding="0">
  <tr>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Project</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Modules</strong></span></td>
    <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64.gif">Diagram</a></td>
    <td class="TABCOLOR2">A full featured MIDIbox64</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64_lc.gif">Diagram</a></td>
    <td class="TABCOLOR2">A low-cost variant of MIDIbox64</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e.gif">Diagram</a></td>
    <td class="TABCOLOR2">A MIDIbox64E with 16 rotary encoders, 16 LED rings and 32 buttons</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e_lc.gif">Diagram</a></td>
    <td class="TABCOLOR2">A low-cost variant of MIDIbox64E with 1 rotary encoder and 30 buttons</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e_full.gif">Diagram</a></td>
    <td class="TABCOLOR2">Another variant of MIDIbox64E with 64 rotary encoders and 64 LED rings</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midio128_v2.html">MIDIO128_V2</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midio128.gif">Diagram</a></td>
    <td class="TABCOLOR2">A MIDI console with 128 buttons and 128 LEDs</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midimon.html">MIDImon</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midimon.gif">Diagram</a></td>
    <td class="TABCOLOR2">A MIDI-Monitor</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midimon.html">MIDImon</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midimon_mtc.gif">Diagram</a></td>
    <td class="TABCOLOR2">A MIDI-Monitor with MTC display</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midimerger.html">MIDImerger</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midimerger.gif">Diagram</a></td>
    <td class="TABCOLOR2">A MIDI merger</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midifilter.html">MIDIfilter</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_midifilter.gif">Diagram</a></td>
    <td class="TABCOLOR2">A programmable MIDIfilter/processor</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox_sid.html">MIDIbox SID</a></td>
    <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v3.gif">Diagram</a></td>
    <td class="TABCOLOR2">A MIDI synthesizer</td>
  </tr>
  <tr>
    <td class="TABCOLOR2"><a href="midibox_seq.html">MIDIbox SEQ V3</a></td>
    <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v3_interconnections.gif">Diagram</a></td>
    <td class="TABCOLOR2">A MIDI sequencer for the PIC</td>
  </tr>
</table>

## Schematics

Schematics and PCB layouts are published on the MBHP pages for people who want to build the modules on a prototype board, let the PCBs manufacture by a PCB service, or customize the layouts for their own purposes.

All schematics are also published under version control in the <a href="https://github.com/midibox/mios8/tree/master/schematics" target="_blank">schematics folder of the MIOS8 GitHub repository</a>. They have been created with <a href="https://opencircuitdesign.com/xcircuit/" target="_blank">XCircuit</a>, a free schematic editor, so that you can also modify them by yourself.

They can also be used as basis for new PCBs, which are easy to "vibe" these days with the help of AI tools. If you create a new PCB, please take care that the part numbers (R1, C1, IC1, ...) are maintained, so that the documentation is still matching with the new PCB design.

For small quantities of PCBs I can recommend <a href="https://oshpark.com" target="_blank">OSH Park</a>: upload the layout, and you get three boards in good quality for a fair price.

## Premade PCBs and Kits

Premade PCBs, kits, preburned PICs and other MIDIbox parts (encoders, potentiometers, LEDs, ...) can be ordered at <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">Modular Addict's MIDIbox Shop</a>, located in the USA (ships worldwide).

<a href="https://midiphy.com" target="_blank">midiphy</a> doesn't provide the PCBs listed at ucapps.de, but created new designs which are based on MBHP and MIOS32. These are commercial designs, but mostly MIOS32 compatible, and therefore still interesting for MIDIbox users who want to create their own applications!

<!-- FOOTER -->
