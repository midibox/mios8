<!-- HEADER 3 MIDIbox SEQ V4 User Manual --- V3-&gt;V4 Upgrade -->

**[Back to main page...](midibox_seq_manual.html)**

# MIDIbox SEQ V4

# User Manual --- V3-&gt;V4 Upgrade

This chapter lists the requirements for a hardware upgrade from MIDIbox SEQ V3 to the new MIDIbox SEQ V4 firmware.

## Partlist for a complete MIDIbox SEQ V3 upgrade

Assumed, that you already own a MIDIbox SEQ V2 or V3, following parts are required for the upgrade:
- a MBHP_CORE_STM32F4 kit (available in <a href="http://mbhp.avishowtech.com" target="_blank">SmashTV's Shop</a>)
- one or two MBHP_MIDI_IO kits (available in <a href="http://mbhp.avishowtech.com" target="_blank">SmashTV's Shop</a>)
- new ribbon cables for the LCDs + two new 16 pin Female IDC Connectors
- new ribbon cable for the DIN/DOUT modules + 10 pin Female IDC Connectors
- ribbon cable for the DIN/DOUT modules + 10 pin Female IDC Connectors
- A SD card (see also [see also this page](mbhp_sdcard.html)\
  Recommended speed factor: at least 60x - than higher than better!.\
  Recommended size: 256MB..4GB

The upgrade will cost you ca. US $50..$60 (+ shipping)

## Step by Step

<table cellspacing="0" cellpadding="0">
  <tr>
    <td><img src="midibox_seq/mbseqv3_v4_upgrade1.jpg" width="280" height="166" border="0" alt="After the MBHP_CORE_STM32F4 module has been built and tested, you can start to disconnect the cables from your old MBHP_CORE..."></td>
    <td class="TABCOLOR2">After the <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4 module</a> has been built and tested, you can start to disconnect the cables from your old MBHP_CORE module and mount the new one into the case. Hopefully there is enough place for the four MIDI sockets and the USB port at the rear side like in this example (upgrade of Marco Kern's MIDIbox).</td>
  </tr>
  <tr>
    <td><img src="midibox_seq/mbseqv3_v4_upgrade4.jpg" width="280" height="210" border="0" alt="To give you another example - the slot for USB/MIDI of Francois Buat's MIDIbox SEQ."></td>
    <td class="TABCOLOR2">To give you another example - the slot for USB/MIDI of Francois Buat's MIDIbox SEQ.</td>
  </tr>
  <tr>
    <td><img src="midibox_seq/mbseqv3_v4_upgrade5.jpg" width="280" height="138" border="0" alt="Desolder the 16 wire ribbon cables from the two 2x40 LCDs, and create a new one with 1:1 pinning."></td>
    <td class="TABCOLOR2">Desolder the 16 wire ribbon cables from the two 2x40 LCDs, and create a new one with 1:1 pinning.
      <ul class="CL">
        <li><a href="mbhp/mbhp_lcd_pinout_mios32.pdf">J15 pinout of the MBHP_CORE_STM32F4 module</a>
        </li><li><a href="midibox_seq/mbseqv3_v4_upgrade6.jpg">close-up of the wiring</a>
        </li><li><a href="https://www.google.com" target="_blank">google for the datasheet of your LCD if you are still unsure about the pinout.</a>.
      </li></ul>
  </td></tr>
  <tr>
    <td><img src="midibox_seq/mbseqv3_v4_upgrade2.jpg" width="280" height="210" border="0" alt="Create a &quot;splitter&quot; cable for the DIN/DOUT modules by using a 2x10 ribbon cable, one side with a 10 pin female IDC..."></td>
    <td class="TABCOLOR2">Create a "splitter" cable for the DIN/DOUT modules by using a 2x10 ribbon cable, one side with a 10 pin female IDC connector which will be plugged into J8/J9 of the MBHP_CORE_STM32F4 module, the other side splitted for connection to the first DIN and DOUT as shown in <a href="midibox_seq/mbseq_v4_interconnections.pdf">this interconnection diagram</a>.</td>
  </tr>
  <tr>
    <td><img src="midibox_seq/mbseqv3_v4_upgrade3.jpg" width="280" height="116" border="0" alt="DIN/DOUT modules and the LCD should be connected to the MBHP_CORE_STM32F4 module now."></td>
    <td class="TABCOLOR2">DIN/DOUT modules and the LCD should be connected to the MBHP_CORE_STM32F4 module now. Power-on the core to check if they are working (download the firmware if this hasn't been done yet!)</td>
  </tr>
</table>

Feel free to send me pictures of your upgraded MIDIbox, which will be published here!

<!-- FOOTER -->
