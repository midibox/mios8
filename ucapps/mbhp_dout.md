<!-- HEADER 3 MBHP DOUT Module -->

# MIDIbox Hardware Platform, Digital OUT Module

<div><img class="full" src="mbhp/mbhp_dout_r5.jpg" width="500" height="228"></div>

The DOUT module comes with multiple serial registers 74HC595; every register provides 8 digital outputs, which are updated with the latch enable signal RCLK and shifted out with the clock signal SCLK. The advantage of using such shift registers is, that they can be cascaded to a long chain without the need of more than 5 cables to the core module. The DOUT board has been designed on a way which allows to cascade not only the ICs on the board, but also several DOUT modules. But note that it depends on the firmware how much outputs are processed by the core module:
- MIOS8 based applications typically allow to cascade up to 4 modules (=16 DOUT SRs), makes up to 128 digital outputs
- MIOS32 based applications typically allow to cascade up to 8 modules (=32 DOUT SRs), makes up to 256 digital outputs

Some applications also allow to scan the shift registers in a so called "matrix" configuration. E.g. a 8x8 matrix (which is driven by a two DOUT SRs) can drive up to 64 LEDs, a 16x16 matrix could drive up to 256 LEDs. But normally 8x8 matrices are perferred due to higher duty cycle: 8x8 matrices make LED visible at 12.5% of the time which is normally bright enough, 16x16 matrices make LED visible at only 6.2% of the time which is mostly too dark!.

**Please note:** due to historical reasons, the "first LED" is usually located at D7 of an output connector, while on a [MBHP_DIN](mbhp_din.html) module the "first button" is located at D0 of an output connector. See also <a href="https://www.midibox.org/dokuwiki/doku.php?id=din_dout_pintable" target="_blank">this Wiki page</a>. This might be confusing, on the other hand changing these assignments for newer MIDIbox projects might confuse users even more! Therefore please bear with me that this assignment won't be changed anymore (it also has layout advantages)!
<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <p class="DESC"><b>Note:</b> To reduce effort only the DOUTX4 variant is available at <a href="https://www.mikes-elektronikseite.de" target="_blank">Mikes PCB shop</a> and <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">Modular Addict's MIDIbox Shop</a>. If you don't want to etch the modules by yourself, just use the DOUTX4 and stuff just only the ICs which are really required.</p>
  <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data (old PCB) | Quick-view (old PCB)
<i>MBHP_DOUTX4_V1</i> | <a href="mbhp/mbhp_doutx4.pdf">mbhp_doutx4.pdf</a> | <a href="mbhp/mbhp_doutx4_v1.brd">mbhp_doutx4_v1.brd</a> | <a href="mbhp/mbhp_doutx4.gif">mbhp_doutx4.gif</a>
<i>MBHP_DOUTX3_V1</i> | <a href="mbhp/mbhp_doutx3.pdf">mbhp_doutx3.pdf</a> | <a href="mbhp/mbhp_doutx3_v1.brd">mbhp_doutx3_v1.brd</a> | <a href="mbhp/mbhp_doutx3_v1.gif">mbhp_doutx3.gif</a>
<i>MBHP_DOUTX2_V1</i> | <a href="mbhp/mbhp_doutx2.pdf">mbhp_doutx2.pdf</a> | <a href="mbhp/mbhp_doutx2_v2.brd">mbhp_doutx2_v2.brd</a> | <a href="mbhp/mbhp_doutx2_v2.gif">mbhp_doutx2.gif</a>
<i>MBHP_DOUTX1_V2</i> | <a href="mbhp/mbhp_doutx1.pdf">mbhp_doutx1.pdf</a> | (normaly built on veroboard) | (normaly built on veroboard)
<i>MBHP_DOUT_MTC_V1</i> | similar to DOUTX4 | <a href="mbhp/mbhp_dout_mtc_v1.brd">mbhp_dout_mtc_v1.brd</a> | <a href="mbhp/mbhp_dout_mtc_v1.gif">mbhp_dout_mtc.gif</a>
! Module | Schematic | Layout Data (revised PCB) | Quick-view (revised PCB)
<i>MBHP_DOUTX4_R5</i> | <a href="mbhp/mbhp_doutx4_r5.pdf">mbhp_doutx4_r5.pdf</a> | ask SmashTV | <a href="mbhp/mbhp_dout_r5_detail.jpg">mbhp_dout_r5_detail.jpg</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for the SmashTV layout and for the old layout (see below)
<a href="mbhp/mbhp_doutx4_32leds.pdf">mbhp_doutx4_32leds.pdf</a> | 16k | How to connect 32 LEDs (old PCB)
<a href="mbhp/mbhp_doutx1_reed_relays.pdf">mbhp_doutx1_reed_relays.pdf</a> | 9k | How to connect Reed Relays to a DOUT module (old PCB) - see also <a href="mbhp/mbhp_doutx1_reed_relays.jpg">this photo</a>
<a href="mbhp/mbhp_doutx4_ledrings.pdf">mbhp_doutx4_ledrings.pdf</a> | 31k | How to connect 16 LED-rings (old PCB)<br>Note: a 16x16 LED matrix configuration leads to bad LED brightness - a 8x16 matrix configuration is recommended today!
<a href="mbhp/mbhp_doutx4_mtc.pdf">mbhp_doutx4_mtc.pdf</a> | 12k | How to connect 8 LED-digits for the MTC display of <a href="midimon.html">MIDImon</a> (old PCB)
<a href="mbhp/mbhp_dout_8x8leds.pdf">mbhp_dout_8x8leds.pdf</a> | 18k | How to connect a 8x8 LED matrix (new PCB)
<a href="mbhp/mbhp_dout_8x16leds.pdf">mbhp_dout_8x16leds.pdf</a> | 18k | How to connect a 8x16 LED matrix (new PCB) - can also be used for LED rings (8x16 matrix is recommended instead of 16x16 for best brightness)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the DOUTX4 module:</p>
  <dd>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1 | 5 | Interface to CORE:J8 (if LEDs are used). DOUTX4:J1 provides two power pins for 5V/0V, the serial clock, the latch enable and the serial input of the register chain.<br>This port can also be connected with J2 of another DOUTX module.<br> The revised PCB layout from SmashTV uses a 2-row DIL Header instead to simplify the connection to the J8/9 connector of the core module.
J2 | 5 | Interface to another DOUTX4 module. DOUTX4:J2 provides nearly the same pins like J1, just only the serial input of the first IC is replaced by the serial output of the last IC.<br>This port can be connected with J1 of the next DOUTX module.
J3-J6 | 5 | These are the digital output lines, every connector comes with 8 of them and an additional pin for ground. See <a href="mbhp/mbhp_doutx4_32leds.pdf">mbhp_doutx4_32leds.pdf</a> as an example how to connect LEDs to these pins, and <a href="mbhp/mbhp_doutx4_ledrings.pdf">mbhp_doutx4_ledrings.pdf</a> how to connect LED rings.<br><br>The revised PCB layout from SmashTV uses 2-row DIL headers instead so that buttons can be easily connected via 2-row DIL sockets.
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
IC1, IC2, IC3, IC4 | 74HC595 | The digital output shift registers
R1-R32 | 220 | These resistors are required if LEDs should be driven with the output, just to limit the current through the LEDs. If you are using the DOUT module with a MIDIO128, and would like to drive additional logic chips instead of LEDs, these resistors are not required and can be replaced by bridges.<br>If the module is used to drive the LED-Rings of MIDIbox16E, R1-R16 have to be replaced by bridges, see also <a href="mbhp/mbhp_doutx4_ledrings.pdf">mbhp_doutx4_ledrings.pdf</a>
C1-C4 | 100nF | The additional bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 74HC595 as possible.
J* | * | All connectors are optional, the cables can also be soldered directly into the board. Otherwise I suggest SIL headers (header sockets), known from PC motherboards. They are cheap and usefull.
DIL | SOCKETS | Don't forget to buy sockets for the shift registers. 4 * 16 pin DIL sockets are required for the old PCB layout, resp. 4 2x5 DIL sockets for the SmashTV layout.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one DOUTX4 module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link. Please choose the list which matches with your PCB, the connectors and resistors are different!</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# SmashTV layout (MBHP_DOUTX4_R5)
IC1-IC4 | 4 | 74HC595, DIP-16 package (e.g. Texas Instruments SN74HC595N) | [74HC 595](https://www.reichelt.com/de/en/shop/product/shift_register_3-state_output_2_6_v_dil-16-3269) | [SN74HC595N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC595N?qs=IEl3ej0IqwBTHkYa8XPoMQ%3D%3D)
for IC1-IC4 | 4 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C1-C4 | 4 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
R1-R32 | 32 | Resistor 220 Ohm, 1/4W. Alternatively 4 resistor arrays 8 x 220 Ohm, DIP-16 (isolated resistors, they look like ICs) | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | 4 x [4116R-1-221LF](https://www.mouser.com/en/ProductDetail/Bourns/4116R-1-221LF?qs=HO6k8Uo500nFG8aGDjOhHw%3D%3D)
J1, J2 | 2 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J3-J6 | 1 | Pin header 2x40, straight, 2.54 mm pitch. Cut it into 4 pieces with 2x5 pins, the remaining pins are spares. Alternatively 4 pin headers 2x5 | [SL 2X40G 2,54](https://www.reichelt.de/2x40pol-stiftleiste-gerade-rm-2-54-sl-2x40g-2-54-p19498.html) | 4 x [61301021121](https://www.mouser.com/c/?q=61301021121)
Cables | 6 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
Cables | 1 | Ribbon cable, 10 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot) | [AWG 28-10G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_10-pin_grey_3-m_ring-47637) | 10 x [3365/10FT](https://www.mouser.com/en/ProductDetail/3M-Electronic-Solutions-Division/3365-10-CUT-LENGTH?qs=IOh0O5QtZ92VWnFEwLTckA%3D%3D)
# Old layout (MBHP_DOUTX4_V1)
IC1-IC4 | 4 | 74HC595, DIP-16 package (e.g. Texas Instruments SN74HC595N) | [74HC 595](https://www.reichelt.com/de/en/shop/product/shift_register_3-state_output_2_6_v_dil-16-3269) | [SN74HC595N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC595N?qs=IEl3ej0IqwBTHkYa8XPoMQ%3D%3D)
for IC1-IC4 | 4 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C1-C4 | 4 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
100 uF | 1 | Electrolytic capacitor 100 uF, 16V, radial, 2.5 mm pitch. To be added at the power input of the module | [RAD 100/16](https://www.reichelt.com/de/en/electrolytic-capacitor-6-3-x-11-mm-spacing-2-5-mm-rad-100-16-p15101.html) | [ECA-1CM101I](https://www.mouser.com/c/?q=ECA-1CM101I)
R1-R32 | 32 | Resistor 220 Ohm, 1/4W | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | [CFR-25JB-52-220R](https://www.mouser.com/c/?q=CFR-25JB-52-220R)
J* | 1 | Pin header 1x50, straight, 2.54 mm pitch. Cut it into 2 pieces with 5 pins (J1, J2) and 4 pieces with 9 pins (outputs). Optional, the cables can also be soldered directly into the board | [SL 1X50G 2,54](https://www.reichelt.com/de/en/shop/product/50-pin_header_straight_pitch_2_54-19508) | [TSW-150-07-L-S](https://www.mouser.com/ProductDetail/Samtec/TSW-150-07-L-S?qs=FESYatJ8odKFzvZWcO8zSQ%3D%3D)
Cables | 1 | Ribbon cable, 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split into smaller cables | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <p class="DESC">This soldering guide explains how to build a DOUT module based on the revised layout from <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a>. If you want to build a DOUT module based on the old layout (e.g. from <a href="https://www.mikes-elektronikseite.de" target="_blank">Mike</a>) please continue at <a href="mbhp_dout_oldpcb.html">this page</a>.</p>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_dout_r5_2.jpg" width="280" height="139" alt="It's always a good idea to start with the smallest components to simplify mounting."> | It's always a good idea to start with the smallest components to simplify mounting.<br> So, start with the caps: <ul> <li>C1-C4: 100 nF </li></ul>
<img src="mbhp/mbhp_dout_r5_3.jpg" width="280" height="143" alt="Continue with the 4 IC sockets."> | Continue with the 4 IC sockets.
<img src="mbhp/mbhp_dout_r5_4.jpg" width="280" height="142" alt="And then solder the resistors - here I'm using the nice 8x220 Ohm arrays (which look like ICs)."> | And then solder the resistors - here I'm using the nice 8x220 Ohm arrays (which look like ICs). Unfortunately they are only available at <a href="https://www.mouser.com" target="_blank">Mouser</a> (652-4116R-1LF-220). Alternatively mount 32 discrete 220 Ohm resistors (not shown here).
<img src="mbhp/mbhp_dout_r5_5.jpg" width="280" height="132" alt="Thereafter mount the 2x5 SIL headers."> | Thereafter mount the 2x5 SIL headers. As you can see, we are using "polarized" headers for J1 and J2, and DIL headers for J3-J6, so that the silkscreen (which shows the pin names) won't be hidden. It's your personal choice to use "polarized" headers for these connections as well.
<img src="mbhp/mbhp_dout_r5_6.jpg" width="280" height="129" alt="Finally put the 74HC595 ICs into the sockets."> | Finally put the 74HC595 ICs into the sockets. Your module is now ready for use!
<!-- /TABLE -->
<p><img src="mbhp/mbhp_dout_r5_chain.jpg" width="500" height="290" border="0" alt=""><br> Two cascaded DOUTX4 modules connected to J8/9 of a <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module with selfmade IDC cables.</p>
<p><img src="mbhp/mbhp_dindout_r5_chain.jpg" width="500" height="268" border="0" alt=""><br> Two cascaded <a href="mbhp_din.html">DINX4</a> and two DOUTX4 modules connected to J8/9 of a <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module with selfmade IDC cables.<br> <a href="mbhp/mbhp_dindout_cable.jpg">This picture</a> gives you a more detailed view of the special (selfmade) Y cable which has one additional DIL socket at the middle so that the DIN and DOUT chain can be connected to the J8/9 connector of the core module.</p>
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Premade PCB </h2></dt>
   <dd>
   <p class="INFO">Thanks to Tim aka. SmashTV for creating the revised R5 PCB layout. Premade MBHP_DOUTX4 PCBs are available at <a href="https://modularaddict.com/digital-out-dout-pcb-midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.
  </p></dd>
</dl>

<!-- FOOTER -->
