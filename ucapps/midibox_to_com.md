<!-- HEADER 3 MIDIbox-to-COM Interface -->

# MIDIbox-to-COM Interface

### Created in January 2002

The MIDIbox-to-COM interface enables you to connect the MIDIbox to a COM (RS232) port instead of a MIDI port. It saves one MIDI-IN and one MIDI-OUT for your MIDI equipment. The data is transfered about 20% faster than via MIDI.

<a name="Hardware"></a>
<dl>
   <dt><h2>  Hardware Requirements </h2></dt>
   <dd>
<p class="DESC">The MIDI interface of the MIDIbox must be replaced by a RS232 interface. The MAX232 chip does this simple job, it just shifts the TTL voltage levels of the PIC to the -12/+12 V levels of the RS232 port.</p>
    <div><a href="midibox/midibox_com_schematic.gif"><img src="midibox/midibox_com_schematic.gif" width="500"></a></div>
   </dd>
</dl>

<a name="Driver"></a>
<dl>
   <dt><h2>  Driver Requirements </h2></dt>
   <dd>
<p class="DESC">I tested the RS232 interface with the <a href="https://web.archive.org/web/20060926121145/http://www.yamaha.co.uk/xg/html/software/s_serial.htm" target="_blank">CBX serial port driver (old copy from archive.org)</a> by Yamaha and noticed no problems. :)<br>The <a href="https://web.archive.org/web/20090228050809/http://www.edirol.com/index.php?option=com_content&task=view&id=67&Itemid=394" target="_blank">Roland Driver (old copy from archive.org)</a> works also fine (search for serial MIDI driver)!<br>And here a third driver, provided by <a href="https://web.archive.org/web/20090123043534/https://www.kawaius.com/archive/download_archive.html">Kawai for the K5000 workstation (old copy from archive.org)</a>. Nenad reported that the two driver above failed on his computer, but the (much simpler) Kawai driver works.</p>
   </dd>
</dl>

<a name="Firmware"></a>
<dl>
   <dt><h2>  Firmware Requirements </h2></dt>
   <dd>
<p class="DESC"><b>PIC16F</b>: The RS232 interface is supported by MIDIbox Plus since v1.908, MIDIbox64, MIDIbox16E, MIDIbox64SEQ and MIDIO128.</p>
<p class="DESC"><b>PIC18F (MIOS)</b>: MIDIbox-to-COM is part of the operating system. See also the functional description of <a href="mios8_fun.html#MIOS_MIDI_InterfaceSet">MIOS_MIDI_InterfaceSet</a>.</p>
   </dd>
</dl>

<a name="second"></a>
<dl>
   <dt><h2>  How to plug a MIDI device to a MIDIbox with MIDIbox-to-COM Interface</h2></dt>
   <dd>
<p class="DESC">This could work with the <a href="midimerger.html">MIDI Merger</a> project. To use the Merger as a baudrate converter, just change following lines in the MIDI Merger source code:</p>
<pre>
;; code located in init.inc, function: Init_USART:
;;
        SWITCHBANK_0_1
        movlw   (1 << TXEN)     ; set baudrate: 31250
        movwf   TXSTA
        movlw   0x09
        movwf   SPBRG
        SWITCHBANK_1_0
<!---->
must be changed to:
<!---->
        SWITCHBANK_0_1
        movlw   (1 << TXEN) | (1 << BRGH) ; set baudrate: 38400
        movwf   TXSTA
        movlw   0x20
        movwf   SPBRG
        SWITCHBANK_1_0
</pre>
<p class="DESC">On this way, the Hardware UART is clocked with 38400 baud, but the software UART runs with the MIDI baurate anymore. Following interconnections are necessary:</p>
<ul class="CL">
  <li><i>MIDI In1</i> of the merger to MIDI-Out of the MIDI device (i.e. a MIDI Keyboard)</li>
  <li><i>MIDI In2</i> of the merger directly - without optocoupler - to the output of the MAX232 (Pin 12)</li>
  <li><i>MIDI Out</i> of the merger directly - without optocoupler - to the Rx port of the MIDIbox-PIC.
</li></ul>
   </dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schematic/PCB</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midibox_com_schematic.gif">midibox_com_schematic.gif</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">RS232 Interface</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp_ltc.html">MBHP LTC</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">This PCB provides a MIDIbox-to-COM port</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Testing the RS232 interface</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="howto_debug_midi.html">PIC16F MIDI Troubleshooting</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">HowToDebug the MIDI Interface</td>
    </tr>
  </table></dd>
</dl>

<!-- FOOTER -->
