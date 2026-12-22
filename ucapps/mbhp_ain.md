<!-- HEADER 3 MBHP AIN Module -->

# MIDIbox Hardware Platform, Analog IN Module

<div><img class="full" src="mbhp/mbhp_ainx4.jpg" width="500" height="428"></div>

**Note: the MBHP_AIN module is only used by MIOS8 based applications which are running on the [MBHP_CORE](mbhp_core.html) module. For MIOS32 based applications, e.g. running on a [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module, please use [MBHP_AINSER64](mbhp_ainser64.html)!**

The AIN module comes with 4051 multiplexers for analog signals, each multiplexer provides 8 inputs. Currently only the layout for an ainx4 module with 4 multiplexers (=32 inputs) can be found here, I will add some more variations in the future. A full featured MIDIbox64 with 64 pots or faders requires two of these modules.
<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_AINX4_V2</i> | <a href="mbhp/mbhp_ainx4.pdf">mbhp_ainx4.pdf</a> | <a href="mbhp/mbhp_ainx4_v2.brd">mbhp_ainx4_v2.brd</a> | <a href="mbhp/mbhp_ainx4.gif">mbhp_ainx4.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="mbhp/mbhp_ainx4_orderlist.txt">mbhp_ainx4_orderlist.txt</a> | 1k | <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist
<a href="mbhp/mbhp_ainx4_64pots.pdf">mbhp_ainx4_64pots.pdf</a> | 16k | How to connect 64 pots to the <a href="midibox64.html">MIDIbox64</a> with 2 * AINX4
<a href="mbhp/auaimbctg.pdf">auaimbctg.pdf</a> | 11k | Important reminder!
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the ainx4 module:</p>
  <dd>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1, J2, J3, J4 | 8 | Analog inputs of the 4051 multiplexers. Have to be connected with the sliders of pots/faders, or can also be used as CV input (0V/5V), see also the <a href="midibox_ext.html">MIDIbox Extensions Page</a>. All unused analog inputs have to be clamped to ground (Vss), otherwise your MIDIbox will send out a lot of random MIDI events!
J5 | 6 | Interface to J5 of the core module. J5:Vs and J5:Vd are the power pins, J5:A0..J5:A3 are the analog outputs of the multiplexers.<br>If you leave out a 4051, clamp the appr. analog input (J5:A0, ... J5:A3) to ground in order to avoid random MIDI events.
J6 | 3 | Interface to J6 of the core module. These are the address pins of the multiplexers which allow the MIDIbox to select one of eigth inputs, the appr. signal will be routed to the output of the 4051. Connection matrix:<br>AINX4 J5:A -> CORE J6:RC<br>AINX4 J5:B -> CORE J6:SC<br>AINX4 J5:C -> CORE J6:SI<br>The other two pins of J6 of the core module (J6:Vd and J6:Vs) don't have to be connected with the AINX4 module.
J7 | 2 | Power supply pins for the pots/faders.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC">Here a list of the used components. A complete orderlist for <a href="https://www.reichelt.de" target="_blank">Reichelt</a> can be found <a href="mbhp/mbhp_ainx4_orderlist.txt">here</a>, Mouser partlist for the US: see <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV's Website</a>, if you have a orderlist for a distributor on your country, feel free publish it on this page!</p>
  <dd>
<!-- TABLE pins -->
! Part Name | Value | Description
IC1, IC2, IC3, IC4 | 4051 | The analog multiplexers
C1-C4 | 100nF | The additional bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 4051 as possible.
J* | * | All connectors are optional, the cables can also be soldered directly into the board. Otherwise I suggest SIL headers (header sockets), known from PC motherboards. They are cheap and usefull.
DIL | SOCKETS | Don't forget to buy sockets for the 4051 multiplexers. 4 * 16 pin DIL sockets are required.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_ain_1.jpg" width="280" height="123" alt="Start with soldering the 9 bridges which save you from creating a 2-layer board."> | Start with soldering the 9 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)
<img src="mbhp/mbhp_ain_3.jpg" width="280" height="123" alt="Mount the sockets and connectors."> | Mount the sockets and connectors.<br><b>Note:</b> analog experts suggest not to use sockets here, search in the web for the reasons. For beginners I strongly suggest the use of sockets!
<img src="mbhp/mbhp_ain_4.jpg" width="280" height="118" alt="4 additional bridges have to be connected via isolated cables between the analog outputs of the 4051 and J5"> | 4 additional bridges have to be connected via isolated cables between the analog outputs of the 4051 and J5
<img src="mbhp/mbhp_ain_5.jpg" width="280" height="272" alt="This picture shows how to connect two AINX4 modules together."> | This picture shows how to connect two AINX4 modules together. The J6 plugs (address pins) have to be joined 1:1, same with the power supply pins of J5
<img src="mbhp/mbhp_ain_10.jpg" width="280" height="126" alt="Add also the four additional Bypass Caps between Vdd and ground of each chip on the bottom side of the PCB as close to the..."> | Add also the four additional Bypass Caps between Vdd and ground of each chip on the bottom side of the PCB as close to the +5V power input of the 4051 as possible. They improve the power integrity. Since there isn't a ground rail near by the +5V input, I've used a so called "shrink hose" (german: Schrumpfschlauch) to isolate the cap leg which goes to ground.
<img src="mbhp/mbhp_ain_6.jpg" width="280" height="305" alt="Now add the connection cable to the core module."> | Now add the connection cable to the core module. See also the <a href="mbhp/mbhp_midibox64.gif">MIDIbox64 Module Diagramm</a> and <a href="mbhp/mbhp_ainx4_64pots.pdf">mbhp_ainx4_64pots.pdf</a> for further details.
<img src="mbhp/mbhp_ain_7.jpg" width="280" height="254" alt="Connection to the core module."> | Connection to the core module.
<img src="mbhp/mbhp_ain_8.jpg" width="280" height="142" alt="Two AINX4 modules connected with 64 pots (backside)"> | Two AINX4 modules connected with 64 pots (backside)
<img src="mbhp/mbhp_ain_9.jpg" width="280" height="142" alt="Two AINX4 modules connected with 64 pots (frontside)."> | Two AINX4 modules connected with 64 pots (frontside). It's on you how to attach the modules on the chassis
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<!-- FOOTER -->
