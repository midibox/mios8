<!-- HEADER 3 MBHP Burner Module -->

# MIDIbox Hardware Platform, PIC Burner

<div><img src="mbhp/mbhp_burner.jpg" width="501" height="402"></div>

<dl>
   <dt><h2>  Please note...</h2></dt>
   <dd>
<p class="INFO">This module has been discontinued due to problems with newer PC hardware.</p>
<p class="INFO">See "Programming the PIC" chapter at the <a href="mbhp_core.html">MBHP_CORE</a> page for updated info about options today.</p>
  </dd>
</dl>

<dl>
   <dt><h2>  Overview</h2></dt>
   <dd>
<p class="INFO">MBHP_BURNER is compatible to <a href="https://www.sprut.de/electronic/pic/projekte/brenner5/index.htm" target="_blank">Brenner5</a> from <a href="https://www.sprut.de" target="_blank">sprut.de</a> and can be used to program all PICs of the MBHP, especially for the PIC16F87x and PIC16F88(A) (-> <a href="https://www.sprut.de/electronic/soft/pbrenner.htm" target="_blank">PBrenner</a>) and the PIC18F452, PIC18F4550, PIC18F4620 and PIC18F4685 (-> <a href="https://www.sprut.de/electronic/soft/p18/p18.htm" target="_blank">P18</a>) - thanks to sprut.de for this nice piece of software!</p>
<p class="INFO">In difference to "Brenner5", MBHP_BURNER uses a LM317 for an adjustable programming voltage. Pulldown resistors have been added to pin RB5 (for PIC18F) and RB3 (for PIC16F) to ensure that the LVP mode is disabled. The LPT outputs are buffered via Schmitt Triggers, which are especially required for a glitchless clock signal.</p>
  </dd>
</dl>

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
      <td class="TABCOLOR2"><i>MBHP_BURNER_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_burner.pdf">mbhp_burner.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_burner_v1.brd">mbhp_burner_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_burner_v1.gif">mbhp_burner_v1.gif</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_BURNER_V1_PLUS</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_burner.pdf">mbhp_burner.pdf</a> + <a href="mbhp/mbhp_burner_16f88_adapter.pdf">mbhp_burner_16f88_adapter.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_burner_v1_plusC.brd">mbhp_burner_v1_plusC.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_burner_v1_plus.gif">mbhp_burner_v1_plus.gif</a><br><a href="mbhp/mbhp_burner_v1_plus.jpg">mbhp_burner_v1_plus.jpg</a></td>
    </tr>
  </table></dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Additional informations</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_burner_16f88_adapter.pdf">mbhp_burner_16f88_adapter.pdf</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Programming Adapter for PIC16F88 (used by the <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a> project)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_burner_orderlist.txt">mbhp_burner_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table width="100%" cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_burner_1.jpg" width="280" height="272" border="0" alt="Start with soldering the 2 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 2 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_burner_2.jpg" width="280" height="250" border="0" alt="Stuff the components: IC-socket, Resistors, Caps, Diodes, Transistors, Connectors..."></td>
      <td class="TABCOLOR2">Stuff the components: IC-socket, Resistors, Caps, Diodes, Transistors, Connectors...</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_burner_3.jpg" width="281" height="195" border="0" alt="Before putting the ICs into the sockets, adjust the programming voltage like described under &quot;Testing&quot;."></td>
      <td class="TABCOLOR2">Before putting the ICs into the sockets, adjust the programming voltage like described under "Testing".</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_burner_4.jpg" width="279" height="180" border="0" alt="Thereafter plug the PIC into the socket and try to program the chip."></td>
      <td class="TABCOLOR2">Thereafter plug the PIC into the socket and try to program the chip.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_burner_5.jpg" width="281" height="203" border="0" alt="Same circuit on a vectorboard."></td>
      <td class="TABCOLOR2">Same circuit on a vectorboard.</td>
    </tr>
  </table></dd>
  </dd>
   <dd>
<p class="DESC">Michael Klein has written an alternative tutorial in german and english, which can be found under: <a href="https://www.mikes-elektronikseite.de/edrumprojekt.htm" target="_blank">https://www.mikes-elektronikseite.de/edrumprojekt.htm</a></p>
  </dd>
</dl>

<dl>
   <dt><h2>  Testing </h2></dt>
   <dd>
      <ul class="CL">
        <li><b>Never plug a PIC into the socket if you haven't done the initial hardware checks. Also, do not plug in a PIC if the RED or YELLOW LED is lit, because the PIC could be permanently damaged if the pins are getting in touch with an active Vdd/Vpp level before the Vss pins are connected to ground!</b></li>
        <li>Connect the external power supply, the green power LED should light up</li>
        <li>Adjust the programming voltage with pot P1 and measure it at J2:VP (MCLR# pin)
           <ul class="CL">
              <li>12.5V for a PIC18F or PIC16F...A device</li>
              <li>13.1V for a PIC16F... device</li>
           </ul>
        </li>
        <li>Connect MBHP_BURNER to the parallel port</li>
        <li>Start the <a href="https://www.sprut.de/electronic/soft/p18/p18.htm" target="_blank">P18</a> programming software</li>
        <li><div><img src="howtoprog/p18_2.gif" width="631" height="396"></div>If the "programmer detected" message doesn't appear, you can check the parallel port with a simple test adapter which is described in the help file of P18</li>
        <li><div><img src="howtoprog/p18_1.gif" width="631" height="396"></div>Change to the Options->Hardware menu, select the "Tait classic, Brenner5, Brenner3" mode</li>
        <li>switch on Vpp - the red LED should go on. Measure the voltage at the MCLR# pin, it should be the same like adjusted before</li>
        <li>switch off Vpp - the red LED should go off, the voltage at MCLR# should turn to 0V</li>
        <li>switch on Vdd - the yellow LED should go on. Measure the voltage at the Vdd pins, it should be 5V</li>
        <li>switch off Vdd - the yellow LED should go off, the voltage at the Vdd pins should be 0V</li>
        <li>do the same checks with the clock and data pin (RB6 and RB7). The voltage should switch between 0V and 5V</li>
        <li>Click on the "Data In" button - Data In should get the same value like selected with one of the above sData buttons</li>
        <li>If these tests are passing, Vpp and Vdd should be switched off. Thereafter insert the PIC into the socket.</li>
        <li>Click on "Identify PIC in Programmer" -- the right PIC type number should appear in the message screen</li>
        <li><div><img src="howtoprog/p18_3.gif" width="631" height="396"></div>Load the .hex file and click in "write HEX-file into PIC". P18 will program and verify the memory image. An OK message will appear once this is done.</li>
      </ul>
  </dd>
</dl>

<dl>
   <dt><h2>  Troubleshooting </h2></dt>
   <dd>
      <ul class="CL">
         <li>If the PIC cannot be detected, or if the programming procedure works unstable, a printer or scanner driver which is running in background could be the reason - the driver has to be disabled in this case.
         </li><li>Such an issue could also be related to the interface and PIC timing settings. They can be changed under Options->Timing. In order to check the relevance, you could move the sliders to the slowest timings first - once you were able to program the PIC with success, you can try to find the best values.</li>
         <li>Check the cable to the parallel port; in the meantime two guys had problems just because they tried to recycle an older one. A 1:1 LPT cable just only costs 1 EUR at <a href="https://www.reichelt.de" target="_blank">Reichelt</a> (AK 404)</li>
      </ul>
  </dd>
</dl>

<dl>
   <dt><h2>  Burning under Linux </h2></dt>
   <dd>
     <p class="INFO"><a href="http://pikdev.free.fr/" target="_blank">PiKdev</a> is a nice development environment which provides the independent program "pkp" which allows to flash PIC devices from the commandline. The default setup works well with MBHP_BURNER, no additional modifications are required - here my .pkprc file just for documentation:</p>
<tt><pre>
# settings for parallel port device : 
# (use /dev/parports/x if your system is devfs based)
port=/dev/parport0
type=parallel
# pin assignments: negative value means inverted signal
# the following values are working with MBHP_BURNER
vpp=-5
vdd=-4
clock=3
datao=2
datai=10
rw=25
delay=0
</pre></tt>
  </dd>
</dl>

<dl>
   <dt><h2>  Credits </h2></dt>
   <dd>
     <p class="INFO">Most parts of the circuit are inspired from <a href="https://www.sprut.de/electronic/pic/projekte/brenner5/index.htm" target="_blank">Brenner5</a> from sprut.de, and <a href="http://www.rotgradpsi.de/mc/picprog/picproge.html" target="_blank">PICProg</a> from Martin Clausen. Thanks also to Michael Klein, who created the PCB layout.</p>
  </dd>
</dl>

<!-- FOOTER -->
