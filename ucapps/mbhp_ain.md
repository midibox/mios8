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
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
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
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one AINX4 module with 32 inputs. Two modules are required for a <a href="midibox64.html">MIDIbox64</a> with 64 pots or faders! The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
<p class="DESC">In addition you need up to 32 pots or faders per module, linear, with a value of 10k (no logarithmic pots, which are mostly intended for audio).</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
IC1-IC4 | 4 | 4051 analog multiplexer, DIP-16 package (e.g. Texas Instruments CD4051BE) | [MOS 4051](https://www.reichelt.com/cd4051be-mos-4051-p12610.html) | [CD4051BE](https://www.mouser.com/en/ProductDetail/Texas-Instruments/CD4051BE?qs=q2XTDbzbm6DxulBsMcV7tA%3D%3D)
for IC1-IC4 | 4 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C1-C4 | 4 | Ceramic capacitor 100 nF, 2.5 mm pitch. These bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 4051 as possible | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
J1-J7 | 1 | Pin header 1x50, straight, 2.54 mm pitch. Cut off 4 pieces with 8 pins (J1-J4) and one piece with 6 (J5), 3 (J6) and 2 pins (J7). Optional, the cables can also be soldered directly into the board | [SL 1X50G 2,54](https://www.reichelt.com/de/en/shop/product/50-pin_header_straight_pitch_2_54-19508) | [TSW-150-07-L-S](https://www.mouser.com/ProductDetail/Samtec/TSW-150-07-L-S?qs=FESYatJ8odKFzvZWcO8zSQ%3D%3D)
Cables | 1 | Ribbon cable, 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split into smaller cables | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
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
