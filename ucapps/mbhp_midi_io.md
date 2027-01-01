<!-- HEADER 3 MBHP MIDI_IO Module -->

# MIDIbox Hardware Platform, MIDI_IO Module

<div><img class="full" src="mbhp/mbhp_midi_io.jpg" width="550" height="241"></div>

MBHP_MIDI_IO is a MIDI breakout board for the [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module.

It consists of two MIDI IN/OUT pairs and MIDI Activity LEDs which are connected to monoflops.

The input socket J1 has to be connected to J11E of the [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module. J1 of a second MBHP_MIDI_IO can be connected to J2 in order to get 4 MIDI INs/OUTs in total. More modules can't be chained (4 IN/OUT ports maximum).

This approach has the advantage, that the builder can decide by himself, if - and how many - MIDI IOs he wants to add to his MIDIbox.

Note that the MIDI activity indicators are only an optional feature. The circuit will also work without the circuit around the 74HC00 ICs (see schematic).
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd>
<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_MIDI_IO_V1</i> | <a href="mbhp/mbhp_midi_io.pdf">mbhp_midi_io.pdf</a> | to be published | <a href="mbhp/mbhp_midi_io_0.jpg">mbhp_midi_io_0.jpg</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the MBHP_MIDI_IO module:
  <dd></dd></p>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1 | 10 | Connection to J11E of the <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module, resp. to J2 of a second MBHP_MIDI_IO module (to get 4 MIDI IN/OUT ports)
J2 | 10 | Connection to J2 of the first MBHP_MIDI_IO module in the chain to get 4 MIDI IN/OUT ports in total.
J3-J6 | 2 | Optional MIDI Activity LEDs
<!-- /TABLE -->
</dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one MBHP_MIDI_IO module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link. The parts for the MIDI activity indicators are only required if you want to have the LEDs.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# Board
IC1, IC2 | 2 | 6N138 optocoupler, DIP-8 package | [6N 138](https://www.reichelt.com/de/en/optocoupler-6n-138-p2859.html) | [6N138](https://www.mouser.com/ProductDetail/Lite-On/6N138?qs=PByDJ0nQNwrHY388gp7wNw%3D%3D)
for IC1, IC2 | 2 | IC socket, 8 pins (DIP-8) | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
D1, D2 | 2 | 1N4148 diode, DO-35 | [1N 4148](https://www.reichelt.com/de/en/shop/product/switching_diode_100_v_150_ma_do-35-1730) | [1N4148](https://www.mouser.com/ProductDetail/onsemi/1N4148?qs=i4Fj9T%2FoRm8RMUhj5DeFQg%3D%3D)
R1, R3, R5, R6, R8, R10 | 6 | Resistor 220 Ohm, 1/4W (R3, R5, R8, R10: 47 Ohm for 3.3V based MIDI outputs, see below) | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | [CFR-25JB-52-220R](https://www.mouser.com/c/?q=CFR-25JB-52-220R)
R4, R9 | 2 | Resistor 1k, 1/4W | [1/4W 1,0K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_0_kilo-ohms-1315) | [CFR-25JB-52-1K](https://www.mouser.com/c/?q=CFR-25JB-52-1K)
R2, R7 | 2 | Resistor 4.7k, 1/4W | [1/4W 4,7K](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-4-7-kohm-1-4w-4-7k-p1425.html) | [CFR-25JB-52-4K7](https://www.mouser.com/ProductDetail/Yageo/CFR-25JB-52-4K7?qs=oypCK0zG3252T%2FvSUvCH9g%3D%3D)
J1, J2 | 2 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J3-J6 | 4 | MIDI socket: DIN socket, 5 pins (180 degrees), right angle, PCB mounting | [MABP 5S](https://www.reichelt.com/de/en/din-socket-5-pin-semi-circular-printed-version-mabp-5s-p11178.html) | [KCDX-5S-N](https://www.mouser.com/ProductDetail/Kycon/KCDX-5S-N/?qs=uMQTibCNu0QKDGeRAj6hLg%3D%3D)
# MIDI activity indicators (optional)
IC3, IC4 | 2 | 74HC00, DIP-14 package (e.g. Texas Instruments SN74HC00N) | [74HC 00](https://www.reichelt.com/de/en/4-fold-2-input-nand-gates-2--6-v-dil-14-74hc-00-p3119.html) | [SN74HC00N](https://www.mouser.com/ProductDetail/Texas-Instruments/SN74HC00N/?qs=st7IWvlL5%2FiRVQxNj4BeMw%3D%3D)
for IC3, IC4 | 2 | IC socket, 14 pins (DIP-14) | [GS 14](https://www.reichelt.com/de/en/ic-socket-14-pin-double-spring-contact-gs-14-p8206.html) | [1-2199298-3](https://www.mouser.com/c/?q=1-2199298-3)
C1, C2 | 2 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
C3-C6 | 4 | Electrolytic capacitor 10 uF, 16V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
R11, R13, R15, R17 | 4 | Resistor 220 Ohm, 1/4W | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | [CFR-25JB-52-220R](https://www.mouser.com/c/?q=CFR-25JB-52-220R)
R12, R14, R16, R18-R20 | 6 | Resistor 100k, 1/4W | [1/4W 100K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_100_kilo-ohms-1337) | [CFR-25JB-52-100K](https://www.mouser.com/c/?q=CFR-25JB-52-100K)
InA, InB | 2 | LED 3 mm, yellow | [LED 3MM ST GE](https://www.reichelt.com/de/en/led-3-mm-standard-yellow-led-3mm-st-ge-p6830.html) | [WP710A10LYD](https://www.mouser.com/c/?q=WP710A10LYD)
OutA, OutB | 2 | LED 3 mm, red | [LED 3MM ST RT](https://www.reichelt.com/de/en/led-3-mm-standard-red-led-3mm-st-rt-p6828.html) | [WP710A10LID](https://www.mouser.com/c/?q=WP710A10LID)
# Cable to the core module
Cables | 2 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
Cables | 1 | Ribbon cable, 10 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot) | [AWG 28-10G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_10-pin_grey_3-m_ring-47637) | 10 x [3365/10FT](https://www.mouser.com/en/ProductDetail/3M-Electronic-Solutions-Division/3365-10-CUT-LENGTH?qs=IOh0O5QtZ92VWnFEwLTckA%3D%3D)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide</h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_midi_io_1.jpg" width="280" height="124" alt="It's always a good idea to start with the smallest components to simplify mounting."> | It's always a good idea to start with the smallest components to simplify mounting.<br> So, start with the resistors and diodes: <ul class="CL"> <li>R1, R3, R5, R6, R8, R10, R11, R13, R15, R17 = 220 Ohm </li><li>R4, R9 = 1k </li><li>R2, R7 = 4.7k </li><li>R12, R14, R16, R18, R19, R20 = 100k </li><li>D1, D2 = 1N4148 <ul> </ul></li></ul>
<img src="mbhp/mbhp_midi_io_2.jpg" width="280" height="124" alt="Continue with caps and LEDs: C1, C2 = 100 nF C3, C4, C5, C6 = 10 uF (El.Caps - polarity!"> | Continue with caps and LEDs: <ul class="CL"> <li>C1, C2 = 100 nF </li><li>C3, C4, C5, C6 = 10 uF (El.Caps - polarity! Plus leg show to border) </li><li>the 4 LEDs at J3..J6 don't need sockets.<br> Take care for the polarity! Anode (the long leg) shows to the right side! </li></ul>
<img src="mbhp/mbhp_midi_io_3.jpg" width="280" height="123" alt="Mount the IC sockets"> | Mount the IC sockets
<img src="mbhp/mbhp_midi_io_4.jpg" width="280" height="131" alt="And then the DIL Headers and MIDI Sockets"> | And then the DIL Headers and MIDI Sockets
<img src="mbhp/mbhp_midi_io_5.jpg" width="280" height="132" alt="And finally put the ICs into the sockets: IC1, IC2 = 6N138 IC3, IC4 = 74HC00"> | And finally put the ICs into the sockets: <ul class="CL"> <li>IC1, IC2 = 6N138 </li><li>IC3, IC4 = 74HC00 </li></ul>
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<div><img src="mbhp/mbhp_midi_io_chain.jpg" width="550" height="174"></div>

Two MBHP_MIDI_IO modules connected to J11E of the [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module in a chain.
<dl>
  <dt><h2>  Board Modification for 3.3V based MIDI outputs </h2></dt>
  <dd><p class="DESC">If you are planning to use this module for a microcontroller which outputs MIDI OUT at 3.3V level (such as the <a href="mbhp_core_lpc17.html">MBHP_CORE_LPC17</a> module), please change the R3, R5, R8 and R10 resistor values to 47 Ohm, and connect J1:Vd to 3.3V instead of 5V!<br>
This measure is not required for microcontrollers which output 5V, or where MIDI output (Tx) pins can be configured in open drain mode.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">Thanks to Tim aka. SmashTV for the great idea to chain two MBHP_MIDI_IO modules by using a special J1/J2 pin encoding. He also created the PCB layout. PCBs are available at <a href="https://modularaddict.com/midi-i-o-pcb-midibox" target="_blank">Modular Addict</a>.</p><p>
  </p></dd>
</dl>

<!-- FOOTER -->
