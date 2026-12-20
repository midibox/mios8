<!-- HEADER 3 Firmwares for the expired PIC16F -->

# Firmwares for the expired PIC16F

**It's time to say good-bye!**

The PIC16F877 was a loyal companion in the last 4 years, regardless of its memory limitations and bank/page quirks I was able to get a lot out of this microcontroller, but since Microchip released the pin-compatible PIC18F452 it makes no sense to work with the PIC16F family in a hobbyist project anymore.

The PIC18F comes with a lot of advantages, it enabled me to create a powerful operating system called [MIOS](mios.html) which allows to realize application on a more efficient way. Since a MIOS port to the PIC16F family is not possible, and since I stuffed all my MIDIboxes with a PIC18F452 in the meantime, I cannot support PIC16F firmwares anymore.

However, below you will find the final releases of the PIC16F firmwares. They are intended for the guys who already bought a PIC16F877 or who have some spare chips after the hardware migration to MIOS.

Remember: in difference to the MIOS approach these firmwares cannot be uploaded via MIDI. The corresponding .hex file has to be flashed into the chip with a PIC programmer instead.\
The MBHP_CORE module has to be stuffed with a PIC16F877 and a 20 MHz crystal! All modules of the [MIDIbox Hardware Platform](mbhp.html) are compatible to these firmwares.
<dl>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><font size="2"><strong>Program</strong></font></td>
      <td class="TABCOLOR1"><font size="2"><strong>Description</strong></font></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox64_v101b.zip">midibox64_v101b.zip</a></td>
      <td class="TABCOLOR2">MIDIbox64 V1.01b - supports up to 64 pots, 64 buttons, 64 LEDs.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox64seq/midibox64seq_v101.zip">midibox64seq_v101.zip</a></td>
      <td class="TABCOLOR2">MIDIbox64SEQ V1.01 - 4 track * 3 layers analogue style sequencer --- <a href="midibox64seq.html">Link to old manuals</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox16e/midibox16e_v1004.hex.zip">midibox16e_v1004.hex.zip</a></td>
      <td class="TABCOLOR2">MIDIbox16e V1.004 - supports up to 16 rotary encoders, 16 LED rings, 64 buttons, 64 LEDs.<br>Note that in difference to the MIOS based version the rotary encoders and LED rings have to be connected to port J6 and J7 of the core module like shown <a href="mbhp/mbhp_midibox16e.gif">here</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_mf/midibox_mf_v1000.hex.zip">midibox_mf_v1000.hex.zip</a></td>
      <td class="TABCOLOR2">MIDIbox MF V1.000 - supports 8 motorfaders, 64 buttons, 64 LEDs. Note that the faders are driven with 8 bit resolution only. The Motorfader handler has been significantly improved in MIOS.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid/midibox_sid_v1_5b.zip">midibox_sid_v1_5b.zip</a></td>
      <td class="TABCOLOR2">MIDIbox SID V1.5b - almost compatible to the MIOS based version V1.5, therefore useful as single SID synth or as SID slave. The PIC16F version doesn't support a control surface!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128/midio128_v1006.hex.zip">midio128_v1006.hex.zip</a></td>
      <td class="TABCOLOR2">MIDIO128 V1.006 - supports up 128 buttons and 128 LEDs</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon/midimon_v1011.hex.zip">midimon_v1011.hex.zip</a></td>
      <td class="TABCOLOR2">MIDImon V1.011 - note that only the 16 last events are stored in the trace buffer, that the MTC decoder is not reliable, and that the Song position counter overruns at 99</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimerger/midimerger_v1004.hex.zip">midimerger_v1004.hex.zip</a></td>
      <td class="TABCOLOR2">MIDImerger V1.004 - there is no MIOS replacement yet</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midifilter/filter_v1.4.zip">filter_v1.4.zip</a></td>
      <td class="TABCOLOR2">MIDIfilter/processor V1.4 - note that programming a PIC16F doesn't make fun!</td>
    </tr>
  </table></dd>
</dl>

<!-- FOOTER -->
