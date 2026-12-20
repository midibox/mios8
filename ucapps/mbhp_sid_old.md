<!-- HEADER 3 Differences between MBHP_SID_V3 and MBHP_SID_V2 -->

# Differences between MBHP_SID_V3 and MBHP_SID_V2

This page contains some old docs which are only required if you are going to populate the an old version of the SID module. The most current version is documented [here](mbhp_sid.html).\
The main differences:
- the 1 MHz oscillator has been removed from the circuit. If the SID clock runs asynchronous to the PIC, it can happen that the gate of an DCO will be triggered unintentionally. The details are described in <a href="https://www.midibox.org/forum/index.php?topic=5748.0" target="_blank">this forum article</a>\
  Now it's strongly recommended to clock the SID module from Core::J7:SO/PIC Pin #17 instead
- The wiring to J2 has been rearranged, so that a 1:1 connection to J10 of the [Core module](mbhp_core.html) is possible again
- R1 (a 10k pull-up) has been removed, because it was only an artefact from my first experiments and not really required
- two bypass caps C13 and C14 have been added to improve the power integrity.

<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_SID_V2</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v2.pdf">mbhp_sid_v2.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v2.brd">mbhp_sid_v2.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sid_v2.gif">mbhp_sid_v2.gif</a></td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  MBHP_CORE -> MBHP_SID_V2 interconnections </h2></dt>
  <dd>
  <p class="INFO">This diagram shows, how a V2 module has to be connected to the core:
  </p><div><img src="mbhp/mbhp_sid_v2_core_interconnections.gif" width="300" height="730"></div><p>
  </p></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_sid_1.jpg" width="280" height="332" border="0" alt="Start with soldering the 5 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 5 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sid_6.jpg" width="280" height="206" border="0" alt="Add also the two additional Bypass Caps between Vdd and ground (Vss) of each 74HC595 on the bottom side of the PCB as close..."></td>
      <td class="TABCOLOR2">Add also the two additional Bypass Caps between Vdd and ground (Vss) of each 74HC595 on the bottom side of the PCB as close to the +5V power input of the 74HC595 as possible. They improve the power integrity.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sid_2.jpg" width="280" height="265" border="0" alt="Mount all the parts with the exception of the three ICs."></td>
      <td class="TABCOLOR2">Mount all the parts with the exception of the three ICs. Apply power to the module and check the voltage level between pin IC1:Vdd(28) and IC1:Vss(14) - it must be 12V for the 6581 SID, 9V for the 8580 SID.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sid_3.jpg" width="280" height="290" border="0" alt="Now connect port J2 of the SID module with port J10 of the core module like described above - no 1:1 connection!"></td>
      <td class="TABCOLOR2">Now connect port J2 of the SID module with port J10 of the core module like described <b>above - no 1:1 connection!</b><br>Ensure the following voltage levels:<br>
IC1:Vcc(25) - IC1:Vss(14) = 5V<br>
IC2:Vdd(16) - IC2:Vss(8) = 5V<br>
IC3:Vdd(16) - IC3:Vss(8) = 5V<br>
</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sid_4.jpg" width="280" height="365" border="0" alt="As descriped above, the clock must be supplied from Core::J7:SO (PIC Pin #17, which is configured as 1MHz PWM output with..."></td>
      <td class="TABCOLOR2">As descriped above, the clock must be supplied from Core::J7:SO (PIC Pin #17, which is configured as 1MHz PWM output with 1:1 duty cycle) - this requires an additional cross connection between MBHP_SID and MBHP_CORE.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Testing </h2></dt>
  <dd>
    <p class="DESC">Most of the details are described in the <a href="midibox_sid_walkthrough.html">MIDIbox SID Walkthrough</a>. Here a summary in short words: once you've uploaded the <a href="midibox_sid.html">MIDIbox SID</a> application, you can play some notes over MIDI channel #1.<br>If you don't hear a sound, upload the sid_testtone application in order to ensure that the core can access the SID module. If you still don't hear a sound, try the mbsid_interconnection_test in order to check if all interconnections between CORE and SID module are working.<br>These three programs can be downloaded from the <a href="mios_download.html">MIOS Download</a> page.</p>
  </dd>
</dl>

<!-- FOOTER -->
