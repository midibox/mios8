<!-- HEADER 3 MIDImon -->

# MIDI Monitor

### Created in February 2000

<div><img src="midimon/midimon.jpg" width="575"></div>

The MIDI Monitor reports events, which are transmitted over the MIDI cable, in a
readable form.
It is useful for testing the MIDI equipment if no computer is available (ie., like on stage). I use this small thing to debug my MIDI applications.

The monitor shows on a 20x4 character display: MIDI channel, Note On/Off, Aftertouch, Controller,
Program Change, Pitch Bend in text form and SysEx Data in hexadecimal format. With the
two pushbuttons you can scroll through the history. If MIDI Time Code (MTC) is received, it will be displayed in the upper line. Alternatively also the current song position (bar/beat) as well as the BPM can be displayed if MIDI clock events are received.

Optionally an 8 digit LED display can be connected to the monitor which displays the MIDI-Time-Code (or songposition). If you want to use this circuit only as a MTC Monitor, just leave out the LC Display.
<div><img src="midimon/midimon_mtc.jpg" width="575"></div>

<table align="CENTER" cellspacing="2" cellpadding="3">
  <tr>   
     <td><img src="midimon/midimon_disp_strings.jpg" width="320" height="110" alt="Controler Strings"></td>
     <td><p class="INFO">Since version v1.010 controllers will be optionally displayed as text instead of numbers.</p></td>
  </tr>
  <tr>   
     <td><img src="midimon/midimon_disp_mtc.jpg" width="320" height="110" alt="MTC Display"></td>
     <td><p class="INFO">MTC is always displayed in the top line, so that the other events won't vanish from the screen.</p></td>
  </tr>
  <tr>   
     <td><img src="midimon/midimon_disp_mc.jpg" width="320" height="110" alt="MIDI Clock Display"></td>
     <td><p class="INFO">During synchronization via MIDI clock the transmitted informations will be displayed instead of the MIDI Time Code, additionaly the Beats-per-Minute are displayed. <i>Limitation:</i> since the software uses the same resources for MTC and MIDI Clock, both cannot be displayed at the same time.</p></td>
  </tr>
</table>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Schematics</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon/midimon.pdf">midimon.pdf</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">Schematic of the MIDImon</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon/mtc_extension.pdf">mtc_extension.pdf</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">Schematic of the optional MTC LED Display Extension</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_mtc.pdf">mbhp_doutx4_mtc.pdf</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">Connection Diagramm to the <a href="mbhp_dout.html">DOUTX4</a> modul</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>PCBs</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp.html">MBHP</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">see MIDIbox Hardware Platform</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Firmwares</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mios_download.html">MIOS Download</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">MIOS based firmware for PIC18F devices with source code</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="pic16f_firmwares.html">PIC16F Firmwares</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">Firmware for PIC16F877 (expired, don't use it for new MIDIboxes!)</td>
    </tr>
    <tr>
      <td colspan="3" class="TABCOLOR1"><span class="fs-medium"><strong>Misc.</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon/midimon_resarray.jpg">midimon_resarray.jpg</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">How to connect a resistor array (<a href="https://www.reichelt.de" target="_blank">Reichelt</a> part #SIL9-8 10k, EUR 0.12) to the <a href="mbhp_core.html">MBHP_CORE</a> module</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="https://wiki.midibox.org" target="_blank">MIDIbox Wiki</a></td>
      <td class="TABCOLOR2">LINK</td>
      <td class="TABCOLOR2">A lot of additional informations on MIDIbox and MIOS</td>
    </tr>
  </table></dd>
</dl>

<!-- FOOTER -->
