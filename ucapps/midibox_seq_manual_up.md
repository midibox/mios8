<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- V3-&gt;V4 Upgrade -->

**[Back to main page...](midibox_seq_manual.html)**

# MIDIbox SEQ V4

# User Manual --- V3-&gt;V4 Upgrade

This chapter lists the requirements for a hardware upgrade from MIDIbox SEQ V3 to the new MIDIbox SEQ V4 firmware.

## Partlist for a complete MIDIbox SEQ V3 upgrade

Assumed, that you already own a MIDIbox SEQ V2 or V3, following parts are required for the upgrade:
- a MBHP_CORE_STM32F4 module (PCB available at <a href="https://modularaddict.com//core-stm32f4-pcb-midibox" target="_blank">Modular Addict</a>, parts have to be ordered separately, see the [part list](mbhp/mbhp_core_stm32f4_orderlist.txt))
- one or two MBHP_MIDI_IO modules (PCBs available at <a href="https://modularaddict.com//midi-i-o-pcb-midibox" target="_blank">Modular Addict</a>, parts have to be ordered separately, see the [part list](mbhp/mbhp_midi_io_orderlist.txt))
- new ribbon cables for the LCDs + two new 16 pin Female IDC Connectors
- new ribbon cable for the DIN/DOUT modules + 10 pin Female IDC Connectors
- ribbon cable for the DIN/DOUT modules + 10 pin Female IDC Connectors
- A SD card (see also [see also this page](mbhp_sdcard.html)\
  Recommended speed factor: at least 60x - than higher than better!.\
  Recommended size: 256MB..4GB

The upgrade will cost you ca. US $50..$60 (+ shipping)

## Step by Step

<!-- TABLE steps bold=0 -->
![After the MBHP_CORE_STM32F4 module has been built and tested, you can start to disconnect the cables from your old MBHP_CORE...](midibox_seq/mbseqv3_v4_upgrade1.jpg) | After the [MBHP_CORE_STM32F4 module](mbhp_core_stm32f4.html) has been built and tested, you can start to disconnect the cables from your old MBHP_CORE module and mount the new one into the case. Hopefully there is enough place for the four MIDI sockets and the USB port at the rear side like in this example (upgrade of Marco Kern's MIDIbox).
![To give you another example - the slot for USB/MIDI of Francois Buat's MIDIbox SEQ.](midibox_seq/mbseqv3_v4_upgrade4.jpg) | To give you another example - the slot for USB/MIDI of Francois Buat's MIDIbox SEQ.
![Desolder the 16 wire ribbon cables from the two 2x40 LCDs, and create a new one with 1:1 pinning.](midibox_seq/mbseqv3_v4_upgrade5.jpg) | Desolder the 16 wire ribbon cables from the two 2x40 LCDs, and create a new one with 1:1 pinning.
  > <ul class="CL">
  > <li>[J15 pinout of the MBHP_CORE_STM32F4 module](mbhp/mbhp_lcd_pinout_mios32.pdf)</li>
  > <li>[close-up of the wiring](midibox_seq/mbseqv3_v4_upgrade6.jpg)</li>
  > <li>[google for the datasheet of your LCD if you are still unsure about the pinout.](https://www.google.com).</li>
  > </ul>
![Create a &quot;splitter&quot; cable for the DIN/DOUT modules by using a 2x10 ribbon cable, one side with a 10 pin female IDC...](midibox_seq/mbseqv3_v4_upgrade2.jpg) | Create a "splitter" cable for the DIN/DOUT modules by using a 2x10 ribbon cable, one side with a 10 pin female IDC connector which will be plugged into J8/J9 of the MBHP_CORE_STM32F4 module, the other side splitted for connection to the first DIN and DOUT as shown in [this interconnection diagram](midibox_seq/mbseq_v4_interconnections.pdf).
![DIN/DOUT modules and the LCD should be connected to the MBHP_CORE_STM32F4 module now.](midibox_seq/mbseqv3_v4_upgrade3.jpg) | DIN/DOUT modules and the LCD should be connected to the MBHP_CORE_STM32F4 module now. Power-on the core to check if they are working (download the firmware if this hasn't been done yet!)
<!-- /TABLE -->

Feel free to send me pictures of your upgraded MIDIbox, which will be published here!

<!-- FOOTER -->
