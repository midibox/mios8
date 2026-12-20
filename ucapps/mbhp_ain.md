<!-- HEADER 3 MBHP AIN Module -->

# MIDIbox Hardware Platform, Analog IN Module

<div><img src="mbhp/mbhp_ainx4.jpg" width="500" height="428"></div>

**Note: the MBHP_AIN module is only used by MIOS8 based applications which are running on the [MBHP_CORE](mbhp_core.html) module. For MIOS32 based applications, e.g. running on a [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module, please use [MBHP_AINSER64](mbhp_ainser64.html)!**

The AIN module comes with 4051 multiplexers for analog signals, each multiplexer provides 8 inputs. Currently only the layout for an ainx4 module with 4 multiplexers (=32 inputs) can be found here, I will add some more variations in the future. A full featured MIDIbox64 with 64 pots or faders requires two of these modules.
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
      <td class="TABCOLOR2"><i>MBHP_AINX4_V2</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainx4.pdf">mbhp_ainx4.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainx4_v2.brd">mbhp_ainx4_v2.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainx4.gif">mbhp_ainx4.gif</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainx4_orderlist.txt">mbhp_ainx4_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_ainx4_64pots.pdf">mbhp_ainx4_64pots.pdf</a></td>
      <td class="TABCOLOR2">16k</td>
      <td class="TABCOLOR2">How to connect 64 pots to the <a href="midibox64.html">MIDIbox64</a> with 2 * AINX4</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/auaimbctg.pdf">auaimbctg.pdf</a></td>
      <td class="TABCOLOR2">11k</td>
      <td class="TABCOLOR2">Important reminder!</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the ainx4 module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1, J2, J3, J4</td>
      <td class="TABCOLOR2">8</td>
      <td class="TABCOLOR2">Analog inputs of the 4051 multiplexers. Have to be connected with the sliders of pots/faders, or can also be used as CV input (0V/5V), see also the <a href="midibox_ext.html">MIDIbox Extensions Page</a>. All unused analog inputs have to be clamped to ground (Vss), otherwise your MIDIbox will send out a lot of random MIDI events!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5</td>
      <td class="TABCOLOR2">6</td>
      <td class="TABCOLOR2">Interface to J5 of the core module. J5:Vs and J5:Vd are the power pins, J5:A0..J5:A3 are the analog outputs of the multiplexers.<br>If you leave out a 4051, clamp the appr. analog input (J5:A0, ... J5:A3) to ground in order to avoid random MIDI events.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J6</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">Interface to J6 of the core module. These are the address pins of the multiplexers which allow the MIDIbox to select one of eigth inputs, the appr. signal will be routed to the output of the 4051. Connection matrix:<br>AINX4 J5:A -> CORE J6:RC<br>AINX4 J5:B -> CORE J6:SC<br>AINX4 J5:C -> CORE J6:SI<br>The other two pins of J6 of the core module (J6:Vd and J6:Vs) don't have to be connected with the AINX4 module.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J7</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Power supply pins for the pots/faders.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC">Here a list of the used components. A complete orderlist for <a href="https://www.reichelt.de" target="_blank">Reichelt</a> can be found <a href="mbhp/mbhp_ainx4_orderlist.txt">here</a>, Mouser partlist for the US: see <a href="http://mbhp.coinoptech.com" target="_blank">SmashTV's Website</a>, if you have a orderlist for a distributor on your country, feel free publish it on this page!</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Part Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Value</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC1, IC2, IC3, IC4</td>
      <td class="TABCOLOR2">4051</td>
      <td class="TABCOLOR2">The analog multiplexers</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C1-C4</td>
      <td class="TABCOLOR2">100nF</td>
      <td class="TABCOLOR2">The additional bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 4051 as possible.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J*</td>
      <td class="TABCOLOR2">*</td>
      <td class="TABCOLOR2">All connectors are optional, the cables can also be soldered directly into the board. Otherwise I suggest SIL headers (header sockets), known from PC motherboards. They are cheap and usefull.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">DIL</td>
      <td class="TABCOLOR2">SOCKETS</td>
      <td class="TABCOLOR2">Don't forget to buy sockets for the 4051 multiplexers. 4 * 16 pin DIL sockets are required.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_ain_1.jpg" width="280" height="123" border="0" alt="Start with soldering the 9 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 9 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ain_3.jpg" width="280" height="123" border="0" alt="Mount the sockets and connectors."></td>
      <td class="TABCOLOR2">Mount the sockets and connectors.<br><b>Note:</b> analog experts suggest not to use sockets here, search in the web for the reasons. For beginners I strongly suggest the use of sockets! </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ain_4.jpg" width="280" height="118" border="0" alt="4 additional bridges have to be connected via isolated cables between the analog outputs of the 4051 and J5"></td>
      <td class="TABCOLOR2">4 additional bridges have to be connected via isolated cables between the analog outputs of the 4051 and J5</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ain_5.jpg" width="280" height="272" border="0" alt="This picture shows how to connect two AINX4 modules together."></td>
      <td class="TABCOLOR2">This picture shows how to connect two AINX4 modules together. The J6 plugs (address pins) have to be joined 1:1, same with the power supply pins of J5</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ain_10.jpg" width="280" height="126" border="0" alt="Add also the four additional Bypass Caps between Vdd and ground of each chip on the bottom side of the PCB as close to the..."></td>
      <td class="TABCOLOR2">Add also the four additional Bypass Caps between Vdd and ground of each chip on the bottom side of the PCB as close to the +5V power input of the 4051 as possible. They improve the power integrity. Since there isn't a ground rail near by the +5V input, I've used a so called "shrink hose" (german: Schrumpfschlauch) to isolate the cap leg which goes to ground.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ain_6.jpg" width="280" height="305" border="0" alt="Now add the connection cable to the core module."></td>
      <td class="TABCOLOR2">Now add the connection cable to the core module. See also the <a href="mbhp/mbhp_midibox64.gif">MIDIbox64 Module Diagramm</a> and <a href="mbhp/mbhp_ainx4_64pots.pdf">mbhp_ainx4_64pots.pdf</a> for further details.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ain_7.jpg" width="280" height="254" border="0" alt="Connection to the core module."></td>
      <td class="TABCOLOR2">Connection to the core module.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ain_8.jpg" width="280" height="142" border="0" alt="Two AINX4 modules connected with 64 pots (backside)"></td>
      <td class="TABCOLOR2">Two AINX4 modules connected with 64 pots (backside)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_ain_9.jpg" width="280" height="142" border="0" alt="Two AINX4 modules connected with 64 pots (frontside)."></td>
      <td class="TABCOLOR2">Two AINX4 modules connected with 64 pots (frontside). It's on you how to attach the modules on the chassis</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<!-- FOOTER -->
