<!-- HEADER 3 MBHP DOUT Module (old Layout) -->

# MIDIbox Hardware Platform, Digital OUT Module, old Layout

<div><img class="full" src="mbhp/mbhp_doutx4.jpg" width="500" height="400"></div>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <p class="DESC">This soldering guide explains how to build a DOUT module based on the old layout (e.g. from <a href="http://www.mikes-elektronikseite.de" target="_blank">Mike</a>). If you want to build a module based on the revised layout from <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a> please continue at <a href="mbhp_dout.html">this page</a>.</p>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_dout_1.jpg" width="280" height="118" alt="Start with soldering the 15 bridges which save you from creating a 2-layer board."> | Start with soldering the 15 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-) Note that the 5 bridges between Pin 13 of the ICs and Vss (ground) and Pin 15 -> J6:D0 will be soldered at the bottom side!
<img src="mbhp/mbhp_dout_2.jpg" width="280" height="119" alt="Mount the IC-sockets before continuing."> | Mount the IC-sockets before continuing.
<img src="mbhp/mbhp_dout_3.jpg" width="280" height="119" alt="This picture shows the 5 additional bridges, realized with isolated cables."> | This picture shows the 5 additional bridges, realized with isolated cables.
<img src="mbhp/mbhp_dout_5.jpg" width="280" height="100" alt="Add also the four additional Bypass Caps between Vdd and ground (Vss) of each chip on the bottom side of the PCB as close to..."> | Add also the four additional Bypass Caps between Vdd and ground (Vss) of each chip on the bottom side of the PCB as close to the +5V power input of the 74HC595 as possible. Add an additional cap (100 uF) at the power input of the DOUT module. These caps improve the power integrity.
<img src="mbhp/mbhp_dout_4.jpg" width="280" height="101" alt="A full stuffed DOUTX4 module within a MIDIbox64."> | A full stuffed DOUTX4 module within a MIDIbox64.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<!-- FOOTER -->
