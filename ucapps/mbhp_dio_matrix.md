<!-- HEADER 3 MBHP_DIO_MATRIX Module -->

# MIDIbox Hardware Platform, DIO_MATRIX Module

<div><img class="full" src="mbhp/mbhp_dio_matrix.jpg" width="550" height="265"></div>

The MBHP_DIO_MATRIX module has been initially be designed for the [MIDIO128](midio128.html) and [MIDIbox KB](midibox_kb.html) project to simplify connections to keyboard matrices. It's compatible to the [MBHP_DIN](mbhp_din.html) and [MBHP_DOUT](mbhp_dout.html) module, which means that it's for example possible to use it as a replacement when only two DIN and two DOUT shift registers are needed for a project, or when the special pinout of the digital in- and output pins lead to a better wiring to the frontpanel.

The digital input part consists of two 74HC165 based serial shift registers; every register provides 8 digital inputs which are sampled with the latch enable signal LD, and shifted out with the clock signal SCLK.\
The digital output part consists of two 74HC595 based serial shift registers; every register provides 8 digital outputs which are updated with the latch enable signal RCLK, and shifted out with the clock signal SCLK.

The advantage of using such shift registers is, that they can be cascaded to a long chain without the need of more than 6 cables to the core module. This means that multiple MBHP_DIO_MATRIX modules can be connected in order to enhance the number of inputs and outputs. Normaly up to 16 DIN and up to 16 DOUT shift registers are supported by [MIOS or MIOS32 based applications](mios.html), [MIDIbox NG](midibox_ng.html) even allows to connect up to 32 DIN and 32 DOUT registers in a chain!

By connecting multiple buttons to a matrix, it's possible to scan multiple rows as shown in [this schematic](midio128/midio128_v3_dio_scanmatrix.pdf).

Additional connection diagrams for Fatar keyboards can be found at the [MIDIbox KB](midibox_kb.html)

project side.

Please note that the module could also be used for many other projects whenever they support matrices if not explicitely mentioned. Just translate "DIN shift register" and "DOUT shift register" to the schematic of the MBHP_DIO_MATRIX module! :-)

It's even possible to connect buttons (or encoders) and LEDs directly to the MBHP_DIO_MATRIX module as shown in [this schematic](mbhp/mbhp_dio_matrix_button_led_directly.pdf).
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_DIO_MATRIX_V1</i> | <a href="mbhp/mbhp_dio_matrix.pdf">mbhp_dio_matrix.pdf</a> | <a href="mbhp/mbhp_dio_matrix_v1.brd">mbhp_dio_matrix_v1.brd</a> | <a href="mbhp/mbhp_dio_matrix_v1.png">mbhp_dio_matrix_v1.png</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<a href="mbhp/mbhp_dio_matrix_8x8buttons.pdf">mbhp_dio_matrix_8x8buttons.pdf</a> | 23k | How to connect a 8x8 Button matrix
<a href="mbhp/mbhp_dio_matrix_8x16buttons.pdf">mbhp_dio_matrix_8x16buttons.pdf</a> | 38k | How to connect a 8x16 Button matrix
<a href="mbhp/mbhp_dio_matrix_8x8leds.pdf">mbhp_dio_matrix_8x8leds.pdf</a> | 17k | How to connect a 8x8 LED matrix
<a href="mbhp/mbhp_dio_matrix_8x16buttons_8x8leds.pdf">mbhp_dio_matrix_8x16buttons_8x8leds.pdf</a> | 50k | How to connect a 8x16 Button and 8x8 LED matrix
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the DIO_MATRIX module:
  <dd></dd></p>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1 | 10 | Interface to CORE:J8/J9. DINX4:J1 provides two power pins for 5V/Ground, the serial clock, the latch enable and the serial input and output of the register chain.<br>This port can also be connected with J2 of another DIO_MATRIX, DIN or DOUT module.
J2 | 10 | Interface to another DIO_MATRIX, DIN or DOUT module. DINX4:J2 provides nearly the same pins like J1, just only the serial in- and output of the last shift register is connected instead of the out- and input of the first one to realize a cascaded serial chain.
J3 and J4 | 16 | 8 digital inputs (I0..I7) and 8 digital outputs (O7..O0). Note that the outputs are reversed; all firmwares take care for this, means: with the first (leftmost) input pin is usually connected to I0, the first (leftmost) output pin is connected to O7.
J5 | 2 | Provides a +5V (=Vd) and ground (=Vs) output.<br> While in a matrix configuration the ground isn't relevant, it becomes important when buttons and LEDs are <a href="mbhp/mbhp_dio_matrix_button_led_directly.pdf">directly connected</a>
J6 | 3 | A jumper has to be connected to this port to select pull-up or pull-down behaviour for the digital inputs. For most projects the pull-up behaviour should be selected! The pull-down behaviour might be required for adaption to existing keyboard matrices with reversed diodes.
<!-- /TABLE -->
</dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one DIO_MATRIX module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
IC1, IC2 | 2 | 74HC595, DIP-16 package (e.g. Texas Instruments SN74HC595N) | [74HC 595](https://www.reichelt.com/de/en/shop/product/shift_register_3-state_output_2_6_v_dil-16-3269) | [SN74HC595N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC595N?qs=IEl3ej0IqwBTHkYa8XPoMQ%3D%3D)
IC3, IC4 | 2 | 74HC165, DIP-16 package (e.g. Texas Instruments SN74HC165N) | [74HC 165](https://www.reichelt.com/de/en/8bit-piso-shift-regis--74hc-165-p3155.html) | [SN74HC165N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC165N?qs=bvpNxolhIUPhyI98TAZx%2Fg%3D%3D)
for IC1-IC4 | 4 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C1-C4 | 4 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
RN1-RN4 | 4 | Resistor array 5 x 10k, SIL-6 (6 pins, pin 1 is the common pin) | [SIL 6-5 10K](https://www.reichelt.com/de/en/shop/product/resistor_network_5_x_10_kohm_2_sil-6-17791) | [4606X-101-103LF](https://www.mouser.com/en/ProductDetail/Bourns/4606X-101-103LF?qs=Qv7qbSW4mEHqAfbN3SBBUw%3D%3D)
J1, J2 | 2 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J3, J4 | 2 | Box header 2x8, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 16G](https://www.reichelt.com/de/en/shop/product/box_connector_16-pin_straight-22822) | [61201621621](https://www.mouser.com/c/?q=61201621621)
J5, J6 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut off 1 piece with 2 pins and 1 piece with 3 pins, the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
for J6 | 1 | Jumper, 2.54 mm pitch | [JUMPER 2,54GL RT](https://www.reichelt.com/de/en/shop/product/jumper_red_with_lug-9018) | [M7567-05](https://www.mouser.com/c/?q=M7567-05)
Cables | 2 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
Cables | 2 | IDC socket 2x8, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 16](https://www.reichelt.com/de/en/shop/product/16-pin_idc_socket_with_strain_relief-14573) | [61201623021](https://www.mouser.com/ProductDetail/Wurth-Elektronik/61201623021?qs=ZtY9WdtwX57DLOr1z4RBOw%3D%3D)
Cables | 1 | Ribbon cable, 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split for the 2x5 connectors | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide</h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_dio_matrix_1.jpg" width="280" height="139" alt="It's always a good idea to start with the smallest components to simplify mounting."> | It's always a good idea to start with the smallest components to simplify mounting.<br> So, start with the resistor networks and caps: <ul class="CL"> <li>C1-C4 = 100 nF </li><li>RN1-RN4 = 5x10k<br> <b>Attention:</b> take care for the polarity! The dot on the resistor network marks pin 1! </li></ul>
<img src="mbhp/mbhp_dio_matrix_2.jpg" width="280" height="140" alt="Continue with the IC sockets"> | Continue with the IC sockets
<img src="mbhp/mbhp_dio_matrix_4.jpg" width="280" height="195" alt="Thereafter mount the connectors J1..J6."> | Thereafter mount the connectors J1..J6.<br> You could already stuff the pull selection jumper at J6, because it's essential! For "normal" projects the Pull-Up option has to be selected.
<img src="mbhp/mbhp_dio_matrix_5.jpg" width="280" height="135" alt="Put the ICs into the sockets: IC3 and IC4 = 74HC165 (&quot;DINs&quot;) IC1 and IC2 = 74HC595 (&quot;DOUTs&quot;)"> | Put the ICs into the sockets: <ul class="CL"> <li>IC3 and IC4 = 74HC165 ("DINs") </li><li>IC1 and IC2 = 74HC595 ("DOUTs") </li></ul>
<img src="mbhp/mbhp_dio_matrix_6.jpg" width="280" height="222" alt="Prepare the 1:1 ribbon cable to the core module (resp. to the output of another DIO_MATRIX, DIN or DOUT module)"> | Prepare the 1:1 ribbon cable to the core module (resp. to the output of another DIO_MATRIX, DIN or DOUT module)
<img src="mbhp/mbhp_dio_matrix_7.jpg" width="280" height="144" alt="Please note that it's intended that the cable is somehow twisted by 180 degree!"> | Please note that it's intended that the cable is somehow twisted by 180 degree!
<img src="mbhp/mbhp_dio_matrix_8.jpg" width="280" height="212" alt="When you turn the module at the side of the MBHP_CORE_LPC17 module, you will see the plan! ;-)"> | When you turn the module at the side of the <a href="mbhp_core_lpc17.html">MBHP_CORE_LPC17</a> module, you will see the plan! ;-)
<img src="mbhp/mbhp_dio_matrix_9.jpg" width="280" height="189" alt="This picture shows a setup where a DINX4 and DOUTX4 module by SmashTV are connected after a MBHP_DIO_MATRIX module."> | This picture shows a setup where a DINX4 and DOUTX4 module by <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a> are connected after a MBHP_DIO_MATRIX module. The same 1:1 ribbon cable can be used here! :-)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Premade PCB </h2></dt>
   <dd>
   <p class="INFO">Thanks to Tim aka. SmashTV for creating the PCB layout. Premade MBHP_DIO_MATRIX PCBs are available at <a href="https://modularaddict.com/dio-matrix-pcb-midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.
  </p></dd>
</dl>

<!-- FOOTER -->
