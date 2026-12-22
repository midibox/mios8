<!-- HEADER 3 MIDIO128 V2 -->

# MIDIO128 V2

### Created in September 2001

**NOTE:** This design is expired! In 2011 MIDIO128 V3 has been developed which replaced the old version. See [this page](midio128.html) for more details.

The MIDIO128 interface enables you to drive up to 128 digital
output pins and to react on up to 128 digital input pins via MIDI.

The main intention of MIDIO128 was to midify an very old orchestrion called Frati. Find a brief description from the owner <a href="https://mmd.foxtail.com/Archives/Digests/199910/1999.10.24.02.html" target="_blank">here</a> and especially <a href="https://web.archive.org/web/20130525085808/https://mmd.foxtail.com/Tech/mvdReijden.html" target="_blank">here (old copy from archive.org)</a>. Someday Willy asked me for assistance because he wanted to build an interface between the orchestrion and his PC in order to record and replay the playrolls via MIDI. It wasn't much effort for me to modify my existing MIDIbox64 design for this purpose, so I just did it. :) Maybe other people are also interested in controlling instruments or electronical devices like lights, motors or just a coffee machine, so I suppose it is a good idea to publish the design.
<dl>
   <dt><h2>  The Hardware </h2></dt>
   <dd>
<p class="DESC">The Hardware design is kept very simple. Since it is based on the <a href="mbhp.html">MBHP</a> and is running under <a href="mios.html">MIOS</a>, it allows a lot of extensions in the future. The PIC is connected with MIDI In/Out ports and two large serial register chains: one chain for the inputs, one for the outputs. If you want to build this project, but don't need 128 IOs, you are allowed to left some shift registers (every shift register includes 8 in- or outputs). It's only important that the last input shift register is terminated with ground level (0V), so that the firmware doesn't recognize invalid values.
   </p></dd>
</dl>

<dl>
   <dt><h2>  The Software </h2></dt>
   <dd>
<p class="DESC">The software captures all 128 inputs within a period of 1 mS. If the status of an input pin has been changed, the program searches for the predefined MIDI event in a big table and sends it out:</p>
<table class="BOX" width="100%" align="CENTER" border width="500" cellspacing="2" cellpadding="3">
  <tr>
    <th> <p class="INFO">Outgoing<br>MIDI Event</p> 
    </th><th> <p class="DESC">On Input pin changes, send:</p>
  </th></tr>
  <tr>
    <td> <p class="INFO"><i>9n xx v1, 9n yy v2</i></p> </td>
    <td> <p class="DESC">Note Event, channel n<br>number xx v1 if input=0V<br>number yy v2 if input=5V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>An xx v1, An yy v2</i></p> </td>
    <td> <p class="DESC">Aftertouch Event, channel n<br>number xx v1 if input=0V<br>number yy v2 if input=5V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>Bn xx v1, Bn yy v2</i></p> </td>
    <td> <p class="DESC">Controller Event, channel n<br>number xx v1 if input=0V<br>number yy v2 if input=5V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>Cn xx</i></p> </td>
    <td> <p class="DESC">Program Change Event, channel n<br>number xx v1 if input=0V<br>number yy v2 if input=5V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>Dn xx</i></p> </td>
    <td> <p class="DESC">Channel Aftertouch Event, channel n</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>En xx v1, En yy v2</i></p> </td>
    <td> <p class="DESC">Pitchbender Event, channel n<br>number xx v1 if input=0V<br>number yy v2 if input=5V</p></td>
  </tr>
</table>
<p class="DESC">On incomming MIDI events, the software searches in another table if an output pin is assigned for the event and sets (or toggles) the pin(s) if it matches:</p>
<table class="BOX" width="100%" align="CENTER" border width="500" cellspacing="2" cellpadding="3">
  <tr>
    <th> <p class="INFO">Incoming<br>MIDI Event</p> 
    </th><th> <p class="DESC">Output pin:</p>
  </th></tr>
  <tr>
    <td> <p class="INFO"><i>9n xx vv</i></p> </td>
    <td> <p class="DESC">0V if vv=00, else 5V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>An xx vv</i></p> </td>
    <td> <p class="DESC">0V if vv=00, else 5V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>Bn xx vv</i></p> </td>
    <td> <p class="DESC">0V if vv=00, else 5V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>Cn xx</i></p> </td>
    <td> <p class="DESC">Two modes are configurable in the midio128.ini file:<br><i>Normal Mode:</i> on incoming program change events, the appr. output pin will just toggle from 0V to 5V and vice versa<br><i>Alternative Mode:</i>on incoming program change events, all output pins (assigned to program change) of the same channel will be set to 0V, but the pin which is assigned to the channel and to the program change value will be set to 5V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>Dn xx</i></p> </td>
    <td> <p class="DESC">Toggle: 0V if output pin currently 5V<br>5V if output pin currently 0V</p></td>
  </tr>
  <tr>
    <td> <p class="INFO"><i>En xx vv</i></p> </td>
    <td> <p class="DESC">0V if vv=00, else 5V</p></td>
  </tr>
</table>
<p class="DESC">The MIDI Events for all IO pins can be configured with the mk_midio128_syx.pl script, which converts a .ini file into a SysEx Dump file. The SysEx dump has to be transfered to the MIDIO128 device via MIDI. On this way you are able to redefine the IOs every time you want without much effort and especially without re-programming the PIC. :)</p>
<p class="DESC"><i>Note that also the polarity of the input and output pins (negative or positive logic) can be configured in the midio128.ini file.</i></p>
<p class="INFO">Alternatively, the configuration can be done with <a href="mios_studio.html">MIOS Studio 2</a>:
</p><div><img src="mios_studio/mios_studio_midio128.png" width="862" height="528"></div>
   </dd>
</dl>

<dl>
   <dt><h2>  MIDI Merger </h2></dt>
   <dd>
<p class="DESC">The MIDI Merger has to be enabled within the midio128.ini file. If activated, the MIDIO128 forwards all incoming MIDI events to the MIDI Out port. This allows you to cascade MIDI devices, i.e. to plug another MIDIO128, a MIDIbox or a keyboard behind or before the MIDIO128.</p>
   </dd>
</dl>

<dl>
   <dt><h2>  Interfacing </h2></dt>
   <dd>
<p class="DESC">Every output pin can drive up to 10-20 mA. This is enough for digital applications or LEDs. In order to control relays, lamps, motors or coffee machines, I recomment a darlington transistor driver like the ULN2803, which is cheap and handy. A datasheet can be found below.</p>
<p class="DESC">The digital input reacts on TTL levels, this means it switches to "0" on a level below 0.5V and switches to "1" on a level above ca. 3V. <b>Don't drive the inputs with voltages above 5V!!!</b> See the MIDIbox64 schematic if you want to use buttons. Optocouplers help to isolate the device from critical machines.</p>
   </dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schematics &amp; PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp.html">MBHP</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">see MIDIbox Hardware Platform</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmware</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mios_download.html">MIOS Download</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Port to PIC18F452 with Source code</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="pic16f_firmwares.html">PIC16F Firmwares</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Firmware for PIC16F877 (expired, don't use it for new MIDIboxes!)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128_v2_changelog.html">ChangeLog</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIDIO128 ChangeLog</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>.syx File Generator</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128/midio128_sysex_implementation.txt">sysex_implementation.txt</a></td>
      <td class="TABCOLOR2">2k</td>
      <td class="TABCOLOR2">Regarding the SysEx format</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Alternative PCBs (see also <a href="mbhp.html">MBHP</a>)</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128/midio128_pcb_rasmus.zip">midio128_pcb_rasmus.zip</a></td>
      <td class="TABCOLOR2">1.38MB</td>
      <td class="TABCOLOR2">PCB Layout by <a href="mailto:rasmail@mail.dk">Rasmus</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128/midio128_pcb_roman.zip">midio128_pcb_roman.zip</a></td>
      <td class="TABCOLOR2">675k</td>
      <td class="TABCOLOR2">PCB Layout by <a href="mailto:roman.krause@online-club.de">Roman Krause</a></td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://web.archive.org/web/20260206081045/http://forum.ucapps.de">MIDIbox Forum (old copy from archive.org)</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Support at the MIDIbox Forum</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox, MIOS and MIDIO128</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox/midi_thru.gif">midi_thru.gif</a></td>
      <td class="TABCOLOR2">50k</td>
      <td class="TABCOLOR2">Optional MIDI Thru Port</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128/relay_example.pdf">relay_example.pdf</a></td>
      <td class="TABCOLOR2">6k</td>
      <td class="TABCOLOR2">How to connect relays to the MIDIO128</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128/uln2803.pdf">uln2803.pdf</a></td>
      <td class="TABCOLOR2">96k</td>
      <td class="TABCOLOR2">ULN2803 datasheet</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx1_reed_relays.pdf">mbhp_doutx1_reed_relays.pdf</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">How to connect Reed Relays to a DOUT module - see also <a href="mbhp/mbhp_doutx1_reed_relays.jpg">this photo</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128/fratipcb.jpg">fratipcb.jpg</a></td>
      <td class="TABCOLOR2">33k</td>
      <td class="TABCOLOR2">A picture of the Frati MIDI Interface</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://web.archive.org/web/20130525085808/https://mmd.foxtail.com/Tech/mvdReijden.html">mvdReijden.html (old copy from archive.org)</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">An article about the MIDIO128 project by Willy van Reijden</td>
    </tr>
  </table></dd>
</dl>

**NOTE:** This design is expired! In 2011 MIDIO128 V3 has been developed which replaced the old version. See [this page](midio128.html) for more details.

<!-- FOOTER -->
