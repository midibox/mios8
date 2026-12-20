<!-- HEADER 3 MIDI Interface Troubleshooting (PIC16F version) -->

# MIDI Interface Troubleshooting (PIC16F version)

*This page has been written for troubleshooting a core module stuffed with the PIC16F877 or PIC16F874. For newer MIOS based PIC18F projects see [this page](howto_debug_midi.html)*

This page gives you some instructions how to debug the MIDI IN/OUT Ports of MIDIbox Plus, MIDIbox64 and MIDIO128.

Click on the pictures for the original size.
<table align="CENTER" cellspacing="20" cellpadding="0">
  <tr>
    <td><a href="https://www.midiox.com" target="_blank"><img src="howtodebug/moxtitle.gif" width="160" alt="Link to the MIDI-OX site"></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Download MIDI-OX from <a href="https://www.midiox.com" target="_blank">this site</a>.</span></td>
  </tr>
  <tr>
    <td><a href="howtodebug/snap1.gif"><img src="howtodebug/snap1.gif" width="160" alt="Start MIDI-OX and configure the MIDI IN/OUT Ports."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Start MIDI-OX and configure the MIDI IN/OUT Ports.</span></td>
  </tr>
  <tr>
    <td><a href="howtodebug/midi_menu.gif"><img src="howtodebug/midi_menu.gif" width="160" alt="Please ensure inside the menu that the events from the MIDI IN ports are not attached to the MIDI OUT ports, because this..."></a></td>
    <td class="gap"></td>
    <td><span class="NORM"> Please ensure inside the menu that the events from the MIDI IN ports are not attached to the MIDI OUT ports, because this could cause a MIDI feedback loop when running the RxTx Test.</span></td>
  </tr>
</table>

## Testing the MIDI OUT Port

<table align="CENTER" cellspacing="20" cellpadding="0">
  <tr>
    <td><a href="howtodebug/test_tx.hex.zip"><img src="howtodebug/download.jpg" width="160" alt="Download Tx Firmware"></a></td>
    <td class="gap"></td>
    <td><span class="NORM">Download the <a href="howtodebug/test_tx.hex.zip">Test Tx</a> Firmware and burn it into your PIC. This firmware runs with all PIC16F87x derivatives at 20 MHz oscillator clock.</span></td>
  </tr>
  <tr>
    <td><a href="howtodebug/midibox_debug_tx.gif"><img src="howtodebug/midibox_debug_tx.gif" width="160" alt="Connect the MIDI OUT of your MIDIbox with the MIDI IN of your computer."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">Connect the MIDI OUT of your MIDIbox with the MIDI IN of your computer. Turn on your MIDIbox. Check the messages in the MIDI-OX window. Every 0.5 seconds a controller should appear on the screen. If not, check the MIDI port configuration of MIDI-OX first.</span></td>
  </tr>
  <tr>
    <td><a href="howtodebug/midi_out_led.gif"><img src="howtodebug/midi_out_led.gif" width="160" alt="If this doesn't help, disconnect the MIDI cable and attach a LED on the MIDI OUT Port."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">If this doesn't help, disconnect the MIDI cable and attach a LED on the MIDI OUT Port. The LED should flicker every 0.5 seconds. If not, the MIDI OUT stuff is not connected correctly, the PIC does not run (check the power supply and the crystal connections) or the PIC burning failed.<br>Note that the LED has a polarity and only flickers if the (-) (short) wire is connected with the Tx pin and the (+) (long) wire via a resistor with +5V.</span></td>
  </tr>
  <tr>
    <td><a href="howtodebug/midi_out_fix.gif"><img src="howtodebug/midi_out_fix.gif" width="160" alt="If the LED flickers but your PC still does not receive MIDI messages, check the polarity of your MIDI plug."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">If the LED flickers but your PC still does not receive MIDI messages, check the polarity of your MIDI plug. One of the most frequently made errors: the two Tx pins are twisted. Just exchange the pins and try it out again.<br>Another reason could be, that the current of the MIDI OUT port is too low. Bypass one of the 220 Ohm resistors and check if the MIDI interface of your computer is able to receive with this fix. <b>NEVER BYPASS BOTH RESISTORS, THIS COULD DAMAGE YOUR MIDI INTERFACE</b> (if it doesn't include a special protection like the MIDIbox).</span></td>
  </tr>
</table>

## Testing the MIDI IN Port

<table align="CENTER" cellspacing="20" cellpadding="0">
  <tr>
    <td><a href="howtodebug/test_rxtx.hex.zip"><img src="howtodebug/download.jpg" width="160" alt="Download RxTx Firmware"></a></td>
    <td class="gap"></td>
    <td><span class="NORM">Download the <a href="howtodebug/test_rxtx.hex.zip">Test RxTx</a> Firmware and burn it into your PIC. This firmware runs with all PIC16F87x derivatives at 20 MHz oscillator clock.</span></td>
  </tr>
  <tr>
    <td><a href="howtodebug/midibox_debug_rxtx.gif"><img src="howtodebug/midibox_debug_rxtx.gif" width="160" alt="Connect the MIDI OUT of your MIDIbox with the MIDI IN of your computer and the MIDI IN of your MIDIbox with the MIDI OUT of..."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">Connect the MIDI OUT of your MIDIbox with the MIDI IN of your computer and the MIDI IN of your MIDIbox with the MIDI OUT of your computer. Turn on your MIDIbox. Activate the MIDI Keyboard in MIDI-OX. Press some keys (Q-W-E-R-T-Y...) and check the messages in the MIDI-OX window. If you only see the KEYBOARD events, the RxTx firmware doesn't forward the incoming MIDI bytes to the MIDI out. If you see a lot of messages after typing once the keyboard, you possibly have a MIDI feedback loop (check the MIDI Port menu). If you see the messages like on the picture (every event twice), your MIDIbox works correctly.</span></td>
  </tr>
  <tr>
    <td><a href="howtodebug/midi_cable_led.gif"><img src="howtodebug/midi_cable_led.gif" width="160" alt="If the forwarding doesn't work, disconnect the MIDI cable from your MIDIbox IN port and attach a LED on the MIDI jack."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">If the forwarding doesn't work, disconnect the MIDI cable from your MIDIbox IN port and attach a LED on the MIDI jack. The LED should flicker when your PC sends a MIDI event. If not, the MIDI OUT port of your PC doesn't work or possibly the MIDI cable is broken?</span></td>
  </tr>
  <tr>
    <td><a href="howtodebug/midi_in_fix.gif"><img src="howtodebug/midi_in_fix.gif" width="160" alt="If the LED flickers but the MIDIbox still does not receive MIDI messages, check the polarity of your MIDI IN and OUT plug."></a></td>
    <td class="gap"></td>
    <td><span class="NORM">If the LED flickers but the MIDIbox still does not receive MIDI messages, check the polarity of your MIDI IN and OUT plug. One of the most frequently made errors: the two pins are twisted. Just exchange the pins and try it out again.<br>Another reason could be, that the current through the MIDI IN port is too low. Change the value of the red marked pullup-resistor (note the different optocouplers for MIDIbox Plus and the other MIDIboxes). For example, try out a 1k, 1.2k, 1.8k, 2.2k resistor -- if you don't own such a resistor, but others, connect two or three in parallel or serial (I hope that you still know the formulas for parallel and serial resistor networks from school ;-).<br><i>New:</i>Two people noticed, that their MIDI In port with CNY17-II works better, when the 220 Ohm resistor is bypassed with a cable. It seems, that the MIDI Out of their PC doesn't bring enough current to drive the CNY17-II.</span></td>
  </tr>
</table>

## Still no success?

- The LED on MIDI Out flickers but your MIDI device (PC, Synth, ...) is not able to receive: Are you using the right crystal? 20 MHz with **parallel cut** is a must. There are also 20 MHz crystals with serial cut, which are mostly used on HF units. But such crystals **don't** work with the PIC microcontroller and could cause a wrong MIDI baudrate.
- Nothing happens: check the power supply. Check if your PIC is burned correctly (use the VERIFY function of your programmer in order to test the flash content). Some people noticed problems with the JDM programmer, but had more luck with Martin Clausens programmer (see the [HowToProg](howtoprog.html) page).
- before giving up: try out the [MIDIbox-to-COM Interface](midibox_to_com.html)
- ...or connect your box directly with the Gameport: [mbhp_midi_gameport.gif](mbhp/mbhp_midi_gameport.gif)

<!-- FOOTER -->
