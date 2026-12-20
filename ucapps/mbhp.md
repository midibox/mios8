<!-- HEADER 3 MIDIbox Hardware Platform -->

# The MIDIbox Hardware Platform

<div><img src="mbhp/mbhp.jpg" alt="" width="499" height="300"></div>

The MIDIbox Hardware Platform is the consequential continuation of my work on MIDI controllers in the last years. It brings down every design to one standardized environment with reusable and exchangeable modules.\
Well, this method is nothing new, did you ever saw the inner life of an old television, or a HIFI system, or a computer, or - of course - a modular synthesizer system? All are consisting of smaller or larger units, which interact over dedicated interfaces. This way of thinking, which simplifies the understanding of complex technical applications, is now also promoted by the MBHP.

The focus of the platform:
- well defined and documented modules
- small, uncomplicated circuits
- realizable on PCBs (single-layer) and prototype boards
- PCBs designed with a freeware CAD program
- different applications for different configurations
- open for future extensions by other hobbyists
- programming examples in the MIOS Download section
- **NON-COMMERCIAL!**

Here are some example diagramms of MIDI applications which can be realized with MBHP - note that all examples are based on the old PIC16F designs, please check also the [MIOS](mios.html) Introduction page!
<dl>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Project</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module Diagramm</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64.gif">mbhp_midibox64.gif</a></td>
      <td class="TABCOLOR2">A full featured MIDIbox64</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64_lc.gif">mbhp_midibox64_lc.gif</a></td>
      <td class="TABCOLOR2">A low-cost variant of MIDIbox64</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e.gif">mbhp_midibox64e.gif</a></td>
      <td class="TABCOLOR2">A MIDIbox64E with 16 rotary encoders, 16 LED rings and 32 buttons</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e_lc.gif">mbhp_midibox64e_lc.gif</a></td>
      <td class="TABCOLOR2">A low-cost variant of MIDIbox64E with 1 rotary encoder and 30 buttons</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midibox64e_full.gif">mbhp_midibox64e_full.gif</a></td>
      <td class="TABCOLOR2">Another variant of MIDIbox64E with 64 rotary encoders and 64 LED rings</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128_v2.html">MIDIO128_V2</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midio128.gif">mbhp_midio128.gif</a></td>
      <td class="TABCOLOR2">A MIDI console with 128 buttons and 128 LEDs</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midio128.html">MIDIO128_V3</a></td>
      <td class="TABCOLOR2"><a href="midio128/midio128_v3_interconnections.png">midio128_v3_interconnections.png</a></td>
      <td class="TABCOLOR2">More advanced version of MIDIO128 which adds USB and OSC support</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon.html">MIDImon</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midimon.gif">mbhp_midimon.gif</a></td>
      <td class="TABCOLOR2">A MIDI-Monitor</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimon.html">MIDImon</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midimon_mtc.gif">mbhp_midimon_mtc.gif</a></td>
      <td class="TABCOLOR2">A MIDI-Monitor with MTC display</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midimerger.html">MIDImerger</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midimerger.gif">mbhp_midimerger.gif</a></td>
      <td class="TABCOLOR2">A MIDI merger</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midifilter.html">MIDIfilter</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_midifilter.gif">mbhp_midifilter.gif</a></td>
      <td class="TABCOLOR2">A programmable MIDIfilter/processor</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_sid.html">MIDIbox SID</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v3.gif">mbhp_sid.gif</a></td>
      <td class="TABCOLOR2">A MIDI synthesizer</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq.html">MIDIbox SEQ V3</a></td>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v3_interconnections.gif">mbhp_seq.gif</a></td>
      <td class="TABCOLOR2">A MIDI sequencer for the PIC</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="midibox_seq.html">MIDIbox SEQ V4</a></td>
      <td class="TABCOLOR2"><a href="midibox_seq/mbseq_v4_interconnections.pdf">mbhp_seq.gif</a></td>
      <td class="TABCOLOR2">A MIDI sequencer for the STM32 and LPC17</td>
    </tr>
  </table></dd>
</dl>

If you are searching for the most flexible solution to build a MIDI Controller, have a look at the [MIDIbox NG](midibox_ng.html) project, which supports almost all MBHP modules!

## Available MBHP Modules

Please use the navigation bar at the left side to display the informations about the official MBHP modules.

## PCBs and Kits

Schematics and PCB layouts are published on the MBHP pages for people who want to etch the boards at home, or customize the layouts for their own purposes.

Alternatively, premade PCBs and even complete Kits can be ordered at:
- <a href="https://modularaddict.com/manufacturer/midibox" target="_blank">Modular Addict's MIDIbox Shop</a>: located in USA (ships worldwide) - PCBs, Kits, preburned PICs, Encoders, Potentiometers, LEDs, and other MIDIbox parts.
- <a href="https://www.mikes-elektronikseite.de" target="_blank">Mikes Elektronikseite</a>: located in Germany (ships worldwide too) - PCBs, Kits, preburned PIC18F452, Parts

**Compare prices and service before ordering!**

<!-- FOOTER -->
