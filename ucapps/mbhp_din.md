<!-- HEADER 3 MBHP DIN Module -->

# MIDIbox Hardware Platform, Digital IN Module

<div><img class="full" src="mbhp/mbhp_din_r5.jpg" width="500" height="229"></div>

The DIN module comes with multiple serial registers 74HC165; every register (SR) provides 8 digital inputs, which are sampled with the latch enable signal LD and shifted out with the clock signal CLK. The advantage of using such shift registers is, that they can be cascaded to a long chain without the need of more than 5 cables to the core module. The DIN board has been designed on a way which allows to cascade not only the ICs on the board, but also several DIN modules. But note that it depends on the firmware how much inputs are processed by the core module:
- MIOS8 based applications typically allow to cascade up to 4 modules (=16 DIN SRs), makes up to 128 digital inputs
- MIOS32 based applications typically allow to cascade up to 8 modules (=32 DIN SRs), makes up to 256 digital inputs

Some applications also allow to scan the shift registers in a so called "matrix" configuration. E.g. a 8x8 matrix (which is driven by a single DOUT SR and captured by a single DIN SR) can scan up to 64 buttons, a 16x16 matrix could scan up to 256 buttons. But normally 8x8 matrices are perferred due to lower latency.
<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <p class="DESC"><b>Note:</b> To reduce effort only the DINX4 variant is available at <a href="https://www.mikes-elektronikseite.de" target="_blank">Mikes PCB shop</a> and <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">Modular Addict's MIDIbox Shop</a>. If you don't want to etch the modules by yourself, just use the DINX4 and stuff just only the ICs which are really required.</p>
  <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data (old PCB) | Quick-view (old PCB)
<i>MBHP_DINX4_V2</i> | <a href="mbhp/mbhp_dinx4.pdf">mbhp_dinx4.pdf</a> | <a href="mbhp/mbhp_dinx4_v2.brd">mbhp_dinx4_v2.brd</a> | <a href="mbhp/mbhp_dinx4.gif">mbhp_dinx4.gif</a>
<i>MBHP_DINX3_V1</i> | similar to DINX4 | <a href="mbhp/mbhp_dinx3_v1.brd">mbhp_dinx3_v1.brd</a> | <a href="mbhp/mbhp_dinx3_v1.gif">mbhp_dinx3.gif</a>
<i>MBHP_DINX2_V1</i> | similar to DINX4 | <a href="mbhp/mbhp_dinx2_v1.brd">mbhp_dinx2_v1.brd</a> | <a href="mbhp/mbhp_dinx2_v1.gif">mbhp_dinx2.gif</a>
<i>MBHP_DINX1_V2</i> | <a href="mbhp/mbhp_dinx1.pdf">mbhp_dinx1.pdf</a> | (normaly built on veroboard) | <a href="mbhp/mbhp_dinx1.jpg">mbhp_dinx1.jpg</a>
! Module | Schematic | Layout Data (revised PCB) | Quick-view (revised PCB)
<i>MBHP_DINX4_R5</i> | <a href="mbhp/mbhp_dinx4_r5.pdf">mbhp_dinx4_r5.pdf</a> | ask SmashTV | <a href="mbhp/mbhp_din_r5_detail.jpg">mbhp_din_r5_detail.jpg</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for the SmashTV layout and for the old layout (see below)
<a href="mbhp/mbhp_dinx4_32buttons.pdf">mbhp_dinx4_32buttons.pdf</a> | 16k | How to connect 32 buttons (old PCB)
<a href="mbhp/mbhp_dinx4_16enc.pdf">mbhp_dinx4_16enc.pdf</a> | 16k | How to connect 16 rotary encoders (old PCB)
<a href="mbhp/mbhp_dinx4_16enc_alps_stec16b03.pdf">mbhp_dinx4_16enc_alps_stec16b03.pdf</a> | 16k | Same for ALPS STEC16B rotary encoders (old PCB)
<a href="mbhp/mbhp_din_8x8buttons.pdf">mbhp_din_8x8buttons.pdf</a> | 23k | How to connect a 8x8 Button matrix (new PCB, requires also a MBHP_DOUTX4 or MBHP_DIO_MATRIX module)
<a href="mbhp/mbhp_din_8x16buttons.pdf">mbhp_din_8x16buttons.pdf</a> | 23k | How to connect a 8x16 Button matrix (new PCB, requires also a MBHP_DOUTX4 or MBHP_DIO_MATRIX module)
<a href="mbhp/alps_stec16b03.lbr">alps_stec16b03.lbr</a> | 3k | Eagle Library for Alps STEC16B03, provided by Jack (you can contact him via PM in the <a href="https://forum.midibox.org" target="_blank">Forum</a>)
<a href="mbhp/mbhp_din_touchsensors.pdf">mbhp_din_touchsensors.pdf</a> | 4k | connection diagram for the touch sensors (old PCB, only supported by MIOS8, not supported by MIOS32!)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the DINX4 module:</p>
  <dd>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1 | 5 | Interface to CORE:J9. DINX4:J1 provides two power pins for 5V/0V, the serial clock, the latch enable and the serial output of the register chain.<br>This port can also be connected with J2 of another DINX module.<br> The revised PCB layout from SmashTV uses a 2-row DIL Header instead to simplify the connection to the J8/9 connector of the core module.
J2 | 5 | Interface to another DINX4 module. DINX4:J2 provides nearly the same pins like J1, just only the serial output of the first IC is replaced by the serial input of the last IC.<br>This port can be connected with J1 of the next DINX module.
J3-J9 | 5 | These are the digital input lines, every connector comes with 4 of them and an additional pin for ground. See <a href="mbhp/mbhp_dinx4_32buttons.pdf">mbhp_dinx4_32buttons.pdf</a> as an example how to connect buttons to these pins, and <a href="mbhp/mbhp_dinx4_16enc.pdf">mbhp_dinx4_16enc.pdf</a> how to connect rotary encoders.<br> The revised PCB layout from SmashTV uses 2-row DIL headers instead so that buttons can be easily connected via 2-row DIL sockets.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
   <dd>
<!-- TABLE pins -->
! Part Name | Value | Description
IC1, IC2, IC3, IC4 | 74HC165 | The digital input shift registers
R1-R32 | 10k | These pull-up resistors are required if buttons are connected to the digital inputs. They ensure that the pins are supplied by defined voltage levels when a button is not closed (pressed). If you are using the DIN module with a MIDIO128, you maybe want to drive the pins "high-active" (which means: +5V = on, 0V = off). In this case please solder the two red isolated cables not to 5V, but to 0V (Vss), so that the resistors act as pull-downs.<br><b>Your MIDIbox will send a lot of random MIDI traffic without these pull-ups, so don't miss them!</b>
C1-C4 | 100nF | The additional bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 74HC165 as possible.
R33-R36 | 10k | 4 additional pull-up resistors. They ensure a defined level if an IC is not plugged into the socket.<br><b>Your MIDIbox will send a lot of random MIDI traffic without these pull-ups, so don't miss them!</b>
J* | * | All connectors are optional, the cables can also be soldered directly into the board. Otherwise I suggest SIL headers (header sockets), known from PC motherboards. They are cheap and usefull.
DIL | SOCKETS | Don't forget to buy sockets for the shift registers. 8 * 5 pin DIL sockets are required for the old PCB layout, resp. 4 2x5 DIL sockets for the SmashTV layout.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one DINX4 module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link. Please choose the list which matches with your PCB, the connectors and resistors are different!</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# SmashTV layout (MBHP_DINX4_R5)
IC1-IC4 | 4 | 74HC165, DIP-16 package (e.g. Texas Instruments SN74HC165N) | [74HC 165](https://www.reichelt.com/de/en/8bit-piso-shift-regis--74hc-165-p3155.html) | [SN74HC165N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC165N?qs=bvpNxolhIUPhyI98TAZx%2Fg%3D%3D)
for IC1-IC4 | 4 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C1-C4 | 4 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
R1-R36 | 8 | Resistor array 5 x 10k, SIL-6 (6 pins, pin 1 is the common pin). Alternatively 36 discrete 10k resistors | [SIL 6-5 10K](https://www.reichelt.com/de/en/shop/product/resistor_network_5_x_10_kohm_2_sil-6-17791) | [4606X-101-103LF](https://www.mouser.com/en/ProductDetail/Bourns/4606X-101-103LF?qs=Qv7qbSW4mEHqAfbN3SBBUw%3D%3D)
J1, J2 | 2 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J3-J6 | 1 | Pin header 2x40, straight, 2.54 mm pitch. Cut it into 4 pieces with 2x5 pins, the remaining pins are spares. Alternatively 4 pin headers 2x5 | [SL 2X40G 2,54](https://www.reichelt.de/2x40pol-stiftleiste-gerade-rm-2-54-sl-2x40g-2-54-p19498.html) | 4 x [61301021121](https://www.mouser.com/c/?q=61301021121)
Cables | 6 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
Cables | 1 | Ribbon cable, 10 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot) | [AWG 28-10G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_10-pin_grey_3-m_ring-47637) | 10 x [3365/10FT](https://www.mouser.com/en/ProductDetail/3M-Electronic-Solutions-Division/3365-10-CUT-LENGTH?qs=IOh0O5QtZ92VWnFEwLTckA%3D%3D)
# Old layout (MBHP_DINX4_V2)
IC1-IC4 | 4 | 74HC165, DIP-16 package (e.g. Texas Instruments SN74HC165N) | [74HC 165](https://www.reichelt.com/de/en/8bit-piso-shift-regis--74hc-165-p3155.html) | [SN74HC165N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC165N?qs=bvpNxolhIUPhyI98TAZx%2Fg%3D%3D)
for IC1-IC4 | 4 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C1-C4 | 4 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
R1-R36 | 36 | Resistor 10k, 1/4W | [1/4W 10K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_10_kilo-ohms-1338) | [CFR-25JB-52-10K](https://www.mouser.com/en/ProductDetail/YAGEO/CFR-25JB-52-10K?qs=oypCK0zG32646UD7yHncYg%3D%3D)
J* | 1 | Pin header 1x50, straight, 2.54 mm pitch. Cut it into 10 pieces with 5 pins. Optional, the cables can also be soldered directly into the board | [SL 1X50G 2,54](https://www.reichelt.com/de/en/shop/product/50-pin_header_straight_pitch_2_54-19508) | [TSW-150-07-L-S](https://www.mouser.com/ProductDetail/Samtec/TSW-150-07-L-S?qs=FESYatJ8odKFzvZWcO8zSQ%3D%3D)
Cables | 1 | Ribbon cable, 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split into smaller cables | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <p class="DESC">This soldering guide explains how to build a DIN module based on the revised layout from <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a>. If you want to build a DIN module based on the old layout (e.g. from <a href="https://www.mikes-elektronikseite.de" target="_blank">Mike</a>) please continue at <a href="mbhp_din_oldpcb.html">this page</a>.</p>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_din_r5_2.jpg" width="280" height="139" alt="It's always a good idea to start with the smallest components to simplify mounting."> | It's always a good idea to start with the smallest components to simplify mounting.<br> So, start with the caps and resistor arrays: <ul> <li>8 5x10k resistor arrays (resp. discrete 36x10k resistors if you don't use resistor arrays) </li><li>C1-C4: 100 nF </li></ul>
<img src="mbhp/mbhp_din_r5_3.jpg" width="280" height="143" alt="Continue with the 4 IC sockets."> | Continue with the 4 IC sockets.
<img src="mbhp/mbhp_din_r5_4.jpg" width="280" height="136" alt="Thereafter mount the 2x5 SIL headers."> | Thereafter mount the 2x5 SIL headers. As you can see, we are using "polarized" headers for J1 and J2, and DIL headers for J3-J6, so that the silkscreen (which shows the pin names) won't be hidden. It's your personal choice to use "polarized" headers for these connections as well.
<img src="mbhp/mbhp_din_r5_5.jpg" width="280" height="130" alt="Finally put the 74HC165 ICs into the sockets."> | Finally put the 74HC165 ICs into the sockets. Your module is now ready for use!
<!-- /TABLE -->
<p><img src="mbhp/mbhp_din_r5_chain.jpg" width="500" height="268" border="0" alt=""><br> Two cascaded DINX4 modules connected to J8/9 of a <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module with selfmade IDC cables.</p>
<p><img src="mbhp/mbhp_dindout_r5_chain.jpg" width="500" height="268" border="0" alt=""><br> Two cascaded DINX4 and two <a href="mbhp_dout.html">DOUTX4</a> modules connected to J8/9 of a <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module with selfmade IDC cables.<br> <a href="mbhp/mbhp_dindout_cable.jpg">This picture</a> gives you a more detailed view of the special (selfmade) Y cable which has one additional DIL socket at the middle so that the DIN and DOUT chain can be connected to the J8/9 connector of the core module.</p>
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Premade PCB </h2></dt>
   <dd>
   <p class="INFO">Thanks to Tim aka. SmashTV for creating the revised R5 PCB layout. Premade MBHP_DINX4 PCBs are available at <a href="https://modularaddict.com/digital-in-din-r5-pcb-midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.
  </p></dd>
</dl>

<!-- FOOTER -->
