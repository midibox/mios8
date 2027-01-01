<!-- HEADER 3 MBHP PIC based Core Module -->

# MIDIbox Hardware Platform, PIC based Core Module

<div><img class="full" src="mbhp/mbhp_core_v3.jpg" width="550" height="400"></div>

The core module is the brain of most projects which are based on the MIDIbox hardware platform. Upcoming applications (which are currently under development) will use the [32bit version](mbhp_core_lpc17.html).

Main part of this module is the PIC18F452, a microcontroller manufactured by <a href="https://www.microchip.com" target="_blank">Microchip</a>. It is clocked at 40 MHz (externaly with a 10 MHz crystal) and offers enough performance to handle analog and digital modules with latencies below 1ms. The PIC is a "system on chip" (SoC), this means, it contains not only a CPU, but also an integrated 32k flash program memory, 1536 bytes data memory, 256 bytes data EEPROM, and a lot of usefull peripherals like AD-converter and UART (for MIDI). I decided to use PIC controllers for my MIDI applications many years ago, and I stayed by this product family because of the low prices and worldwide availability for hobbyists. In distance to other (more modern) microcontrollers, the PIC is easy to program, requires no external memories, is almost non-destroyable and comes in a handy DIP package, so that also electronic beginners can work with this chip without the danger of damaging small SMD pins within some seconds with their soldering iron.

Please note that the memory intensive projects [MIDIbox SEQ V3](midibox_seq.html)/[MIDIbox 808](midibox_808.html) require a PIC18F4620, and [MIDIbox SID V2](midibox_sid.html) a PIC18F4685 instead of PIC18F452. These are pin compatible devices.

If you are planning to program your own application, it's recommended to use a PIC18F452 for highest compatibility with existing MIDIboxes, a <a href="https://www.midibox.org/dokuwiki/doku.php?id=mios_pic18f4620" target="_blank">PIC18F4620</a> for RAM intensive projects (64k flash, 1k EEPROM, 3968 bytes RAM), or a <a href="https://www.midibox.org/dokuwiki/doku.php?id=mios_pic18f4685" target="_blank">PIC18F4685</a> for code intensive projects (96k flash, 1k EEPROM, but only 3328 bytes RAM - provides CAN interface), or to go for the brand new [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module, which gets use of a LPC1769 microcontroller (512k flash, 64k RAM - provides integrated USB interface, Ethernet and much more!).
<dl>
   <dt><h2>  MBHP_CORE_V3 </h2></dt>
   <dd>
<p class="DESC">In the meantime, the core module has reached it's third version. There are some minor improvements in the circuit and layout. However, the old modules can still be used. For the convenience of users who haven't populated an old board yet, a <a href="mbhp_core_old.html">special webpage</a> has been created which contains the old documentation.</p>
  </dd>
</dl>

<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_CORE_V3</i> | <a href="mbhp/mbhp_core_v3.pdf">mbhp_core_v3.pdf</a> | <a href="mbhp/mbhp_core_v3.brd">mbhp_core_v3.brd</a> | <a href="mbhp/mbhp_core_v3.gif">mbhp_core_v3.gif</a>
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
<p class="DESC">Following interfaces are provided by the core module:</p>
  <dd>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1 | 2 | Connection to a powersupply unit (PSU). A 7V-10VAC transformer, or a wall adapter could be used. At least 500 mA is recommended, especially if a backlit display is connected, but MIDIfilter and MIDImerger work also with ca. 100 mA. AC or DC doesn't matter, since the rectifier behind J1 converts to DC anyhow. Also the polarity has not to be taken into account.
J2 | 2 | <b>When used as +5V output:</b> to supply other core modules in a multiprocessor environment, so that you only have to mount the parts for the power supply (X1, IC3, C5, C6) on one core module. <b>Restriction:</b> the 7805 gets very hot when it delivers currents above 500 mA, so only core modules without backlit display like MIDIO128, MIDImerger, MIDIfilter should be supplied over this port.<br> <b>When used as +5V input: </b> for supplying from J2 of another core module, or from an external stabilized Power Supply Unit (PSU). In both cases the voltage regulator (IC3) should not be connected, also the rest of the voltage stabilization circuit between J1 and J2 (X1, C5, C6) can be left out. If the core module (and all connected modules to this branch) drains more than 100 mA, it's recommended to mount C5 directly to J2 (a small cable between the outer soldering pads of the left-out 7805 will do this).<br><b>Please note</b> that supplying multiple core modules from one "main" core is only recommended if the overall circuit doesn't consume more than ca. 500 mA, otherwise the 7805 will get too hot! Especially if LEDs and/or LCDs with backlight are connected to all cores, it's better to spent one 7805 for each core.<br> Examples for J2 wiring can be found in the <a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">SID interconnection diagram</a> and in the <a href="midibox_lc/midibox_ng_switching_psu.pdf">MIDIbox LC PSU example</a>.
J3 | 3 | obsolete since v3
J4 | 4 | Interface to the <a href="mbhp_bankstick.html">BankStick</a>, to MBHP_IIC_* modules like <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a>, and to the <a href="midimerger.html">second MIDI IN port for MIDImerger</a>.
J5 | 10 | Analog sources (like pots) can be connected to this port (8 pots maximum). If multiplexed via <a href="mbhp_ain.html">AIN module</a>, up to 64 pots can be scanned. Remember that <a href="http://www.ucapps.de/mbhp/auaimbctg.pdf">All unused analog inputs must be conncted to ground</a>. There are also some application which use this pin as digital in- or output (mostly described in REAMDE.txt or setup_*.asm file)
J6 | 5 | Interface to the <a href="mbhp_ain.html">AIN module</a> for MIDIbox64 and MIDIbox64E
J7 | 5 | Interface to the <a href="mbhp_mf.html">MF module</a>, sometimes also used for the <a href="mbhp_aout.html">MBHP_AOUT</a> or <a href="mbhp_aout_lc.html">MBHP_AOUT_LC</a> module.
J8 | 5 | Interface to the <a href="mbhp_dout.html">DOUT module</a> chain.
J9 | 5 | Interface to the <a href="mbhp_din.html">DIN module</a> chain.
J10 | 8 | Interface to application specific module extensions like the <a href="mbhp_sid.html">SID module</a>.
J11 | 4 | Provides the MIDI IO at TTL level, interface to the <a href="mbhp_ltc.html">LED/Thru/COM module</a>. Can also be used to cascade multiple core modules in a MIDI chain (see <a href="midibox_link.html">MIDIbox Link</a>). <b>Note:</b> It's possible to distribute the Tx (MIDI Out) signal to multiple cores, but it isn't allowed to connect more than one Tx output to a Rx input. Instead, a <a href="midimerger.html">MIDImerger</a> is necessary to combine multiple MIDI IN sources.
J12 | 3 | MIDI OUT port. See the schematic, how to connect a MIDI socket to this port.
J13 | 3 | MIDI IN port. See the schematic, how to connect a MIDI socket to this port.
J14 | 1 | used by <a href="mios.html">MIOS</a> as touch sensor strobe line. Sometimes also used for debugging purposes.
J15 | 16 | Interface to a <a href="mbhp_lcd.html">LC display module</a>.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC">This table explains what the components are good for. The order numbers can be found in the <a href="#parts">Parts List</a> below.</p>
  <dd>
<!-- TABLE pins -->
! Part Name | Value | Description
IC1 | PIC18F452<br>(or PIC18F4620<br>or PIC18F4685) | The PIC microcontroller, which is running under <a href="mios.html">MIOS</a>.
C1, C2, Q1 | 2*33pF<br>10 MHz for<br>PIC18F*<br>derivatives | The resonant circuit for the internal oscillator of the PIC. <b>Note:</b> a 10 MHz crystal with <i>parallel cut</i> has to be used. There are also crystals for serial resonant circuits available (mostly used in radio applications) which will not deliver the correct frequency in connection with the PIC oscillator.
R1 | 100 | This resistor connects the low-active reset input of the PIC (MCLR#) with +5V. During power-on, a "slow" flank on this input guarantees that the PIC will be reset correctly. You can plug a Reset button to the PIC if you want, this button has to be connected between the MCLR#-Pin and Vss (ground). In this case, the resistor avoids a short during reset.
R2, R12 | 1k | These 1k Resistors to +5V (Pull-Up) are necessary for the IIC interface. Without this resistor the MIDIbox could hang up, frequently reset or send invalid MIDI data once it tries to access an IIC device - therefore please never omit these parts!
R3 | 10k | not really necessary ,-)
T1 | BC337 | controls the current through the LCD backlight
R4 | 1k | protects the base of the BC337 from high currents.
P1 | 10k | With this trimmpot the backlight luminance can be controlled.
P2 | 10k | This trimmpot controlls the LCD contrast
IC2 | 6N138 | Every MIDI device comes with such an optocoupler which isolates the MIDI Input from the device on the other side, just to avoid any damage.<br>For the case that you don't find a 6N138, you can also use a 6N139 (it's pin compatible). Also the 6N136 has been sucessfully tested, but it requires a <a href="mbhp/mbhp_core_6n136_variant.jpg">modification</a> in the circuit (thanks Arto for testing!)
R5, R6 | 5.6k, 1.2k | Pull-Ups/Downs for the optocoupler, values suggested by Bjorn Julin.
D1 | 1N4148 | Protection diode for the MIDI Input which avoids damage on the optocoupler if the MIDI In pins are swapped by fault.
R7, R8, R11 | 220 | protection resistors for the MIDI ports, they limits the current if the MIDI ports are shortened by fault.
R9, R10 | 10k | Pull-Ups for digital inputs, they ensure defined signals if the <a href="mbhp_din.html">DIN modules</a> are not connected.
IC3 | 7805 | A voltage regulator which regulates the incoming voltage to clean 5V independent from the current load and temperature. It allows over 1.0A load current if adequate heat sinking is provided, without heater up to 500mA are ok.
C5, C6 | 2200uF, 330nF | For ripple rejection on the input side of the regulator.
C3, C4 | 10uF, 100nF | For ripple rejection on the circuit side.
C7, C8 | 100nF | The additional bypass caps have to be placed on the bottom side of the PCB, as close to the power pins of the PIC as possible.
X1 | B40C800 | A bridge rectifier for 40V/800mA in a round package. Normaly such a rectifier is only necessary if the board is supplied with AC, but it is recommended to use it also with DC in order to prevent damage if the power lines are twisted. Optionally this rectifier can be replaced by 4 1N4001 diodes like shown in the circuit diagram.
J* | * | All connectors are optional, the cables can also be soldered directly into the board. Otherwise I suggest SIL headers (header sockets), known from PC motherboards. They are cheap and usefull.
DIL | SOCKETS | Don't forget to buy sockets for the PIC and the optocoupler. The PIC requires a 40 pin DIL socket, the optocoupler a 8 pin DIL socket.
MIDI | SOCKETS | 2 MIDI sockets are required for MIDI In/Out.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one MBHP_CORE_V3 module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
<p class="DESC">Note that a new PIC is empty: it has to be programmed before it can be used, or you buy a pre-programmed one. See <a href="#programming-the-pic">Programming the PIC</a>.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# PIC (only one is required)
IC1 | 1 | PIC18F452-I/P, DIP-40 package | [PIC 18F452-I/P](https://www.reichelt.com/de/en/8-bit-picmicro-microcontroller-32-kb-40-mhz-dip-40-pic-18f452-i-p-p58077.html) | [PIC18F452-I/P](https://www.mouser.com/ProductDetail/Microchip-Technology/PIC18F452-I-P/?qs=huzeVNXgovVccIn1hiWGAA%3D%3D)
or | 1 | PIC18F4620-I/P, DIP-40 package, for applications which require this PIC (e.g. <a href="midibox_seq_v3.html">MIDIbox SEQ V3</a>) | [PIC 18F4620-I/P](https://www.reichelt.com/de/en/8-bit-picmicro-microcontroller-64-kb-40-mhz-dip-40-pic-18f4620-i-p-p87025.html) | [PIC18F4620-I/P](https://www.mouser.com/en/ProductDetail/Microchip-Technology/PIC18F4620-I-P?qs=sX%2FisSQq3c4Cme3RX0st5A%3D%3D)
or | 1 | PIC18F4685-I/P, DIP-40 package, for applications which require this PIC (e.g. <a href="midibox_sid.html">MIDIbox SID V2</a>) | - | [PIC18F4685-I/P](https://www.mouser.com/ProductDetail/Microchip-Technology/PIC18F4685-I-P?qs=AG1tZYOK7s5Lf8e6uTe3Bg%3D%3D)
# Components
for IC1 | 1 | IC socket, 40 pins (DIP-40, 15.24 mm row spacing) | [GS 40](https://www.reichelt.com/de/en/ic-socket-40-pin-double-spring-contact-gs-40-p8224.html) | [4840-6000-CP](https://www.mouser.com/c/?q=4840-6000-CP)
IC2 | 1 | 6N138 optocoupler, DIP-8 package | [6N 138](https://www.reichelt.com/de/en/optocoupler-6n-138-p2859.html) | [6N138](https://www.mouser.com/ProductDetail/Lite-On/6N138?qs=PByDJ0nQNwrHY388gp7wNw%3D%3D)
for IC2 | 1 | IC socket, 8 pins (DIP-8) | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
IC3 | 1 | 7805 voltage regulator, 5V, TO-220 | [L 7805 CV](https://www.reichelt.com/de/en/voltage-regulator-fixed-5-v-1-5a-4-to-220-l-7805-cv-p200897.html) | [L7805CV](https://www.mouser.com/ProductDetail/STMicroelectronics/L7805CV/?qs=9NrABl3fj/qplZAHiYUxWg%3D%3D)
Q1 | 1 | 10 MHz crystal, parallel resonant (parallel cut), HC49 package | [10,0000-HC49U-S](https://www.reichelt.com/de/en/shop/product/quartz_10_000000_mhz_-30_ppm_32pf_hc-49us-32846) | [ABL-10.000MHZ-B2](https://www.mouser.com/ProductDetail/ABRACON/ABL-10.000MHZ-B2?qs=aMAwYrhw3fiMCgsGHQrIOQ%3D%3D)
X1 | 1 | Bridge rectifier, 80V, 0.8A or more, round package | [B80C800G VIS](https://www.reichelt.com/de/en/shop/product/bridge_rectifier_round_80_vrms_0_9_a_tht-219411) | [W04G-E4/51](https://www.mouser.com/en/ProductDetail/Vishay-Semiconductors/W04G-E4-51?qs=D6r9GjgEnNO6smGLjWlqbg%3D%3D)
T1 | 1 | BC337 transistor, TO-92. Alternatively 2N3904, but note that the outer pins (E and C) are exchanged, so that it has to be mounted the other way round | [BC 337-16](https://www.reichelt.com/de/en/shop/product/bipolar_transistor_npn_45v_0_8a_0_625w_to-92-4985) | [BC33716TA](https://www.mouser.com/c/?q=BC33716TA)
D1 | 1 | 1N4148 diode | [1N 4148](https://www.reichelt.com/de/en/shop/product/switching_diode_100_v_150_ma_do-35-1730) | [1N4148](https://www.mouser.com/ProductDetail/onsemi/1N4148?qs=i4Fj9T%2FoRm8RMUhj5DeFQg%3D%3D)
C1, C2 | 2 | Ceramic capacitor 33 pF, 2.5 mm pitch | [KERKO 33P](https://www.reichelt.com/de/en/shop/product/ceramic_capacitor_33_p-9290) | [K330J15C0GF5TL2](https://www.mouser.com/c/?q=K330J15C0GF5TL2)
C3, C7, C8 | 3 | Ceramic capacitor 100 nF, 2.5 mm pitch. C7 and C8 have to be placed on the bottom side of the PCB, as close to the power pins of the PIC as possible | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
C4 | 1 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
C5 | 1 | Electrolytic capacitor 2200 uF, 16V, radial, 5 mm pitch | [RAD 2.200/16](https://www.reichelt.com/de/en/elko-radial-2-200-f-16-v-rm-5-0-85-c-2000h-20--rad-2-200-16-p15109.html) | [UVR1C222MHD](https://www.mouser.com/c/?q=UVR1C222MHD)
C6 | 1 | Film capacitor 330 nF, 63V, 5 mm pitch | [MKS2-63 330N](https://www.reichelt.com/de/en/shop/product/mks2_pet_capacitor_330_nf_5_63_vdc_rm_5-12355) | [MKS2C033301C00KSSD](https://www.mouser.com/c/?q=MKS2C033301C00KSSD)
R1 | 1 | Resistor 100 Ohm, 1/4W | [1/4W 100](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-100-ohms-1-4w-100-p1336.html) | [CFR-25JB-52-100R](https://www.mouser.com/ProductDetail/YAGEO/CFR-25JB-52-100R?qs=oypCK0zG326FyEspvm4iyg%3D%3D)
R7, R8, R11 | 3 | Resistor 220 Ohm, 1/4W | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | [CFR-25JB-52-220R](https://www.mouser.com/c/?q=CFR-25JB-52-220R)
R2, R4, R12 | 3 | Resistor 1k, 1/4W | [1/4W 1,0K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_0_kilo-ohms-1315) | [CFR-25JB-52-1K](https://www.mouser.com/c/?q=CFR-25JB-52-1K)
R6 | 1 | Resistor 1.2k, 1/4W | [1/4W 1,2K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_2_kilo-ohms-1321) | [CFR-25JB-52-1K2](https://www.mouser.com/c/?q=CFR-25JB-52-1K2)
R5 | 1 | Resistor 5.6k, 1/4W | [1/4W 5,6K](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-5-6-kohm-1-4w-5-6k-p1439.html) | [CFR-25JB-52-5K6](https://www.mouser.com/c/?q=CFR-25JB-52-5K6)
R3, R9, R10 | 3 | Resistor 10k, 1/4W | [1/4W 10K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_10_kilo-ohms-1338) | [CFR-25JB-52-10K](https://www.mouser.com/en/ProductDetail/YAGEO/CFR-25JB-52-10K?qs=oypCK0zG32646UD7yHncYg%3D%3D)
P1, P2 | 2 | Trimpot 10k, 10 mm, upright (Piher PT10LH) | [PT 10-S 10K](https://www.reichelt.com/de/en/setting-potentiometer-vertical-10mm-10-k-ohm-pt-10-s-10k-p14636.html) | [PT10LH01-103A2020](https://www.mouser.com/c/?q=PT10LH01-103A2020)
# Connectors and cables (optional, the cables can also be soldered directly into the board)
J12, J13 | 2 | MIDI socket: DIN socket, 5 pins (180 degrees), for panel mounting. The Mouser part is a socket for PCB mounting, the cables can be soldered to its pins | [MAB 5S](https://www.reichelt.com/de/en/din-socket-5-pin-semi-circular-mab-5s-p11172.html) | [KCDX-5S-N](https://www.mouser.com/ProductDetail/Kycon/KCDX-5S-N/?qs=uMQTibCNu0QKDGeRAj6hLg%3D%3D)
J1, J2, J4, J5, J11-J14 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut it into 1 piece with 10 pins (J5), 2 pieces with 4 pins (J4, J11), 2 pieces with 3 pins (J12, J13), 2 pieces with 2 pins (J1, J2) and 1 piece with 1 pin (J14), the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
J6-J10, J15 | 1 | Pin header 2x40, straight, 2.54 mm pitch. Cut it into 2 pieces with 2x5 pins (J6/J7, J8/J9), 1 piece with 2x4 pins (J10) and 1 piece with 2x8 pins (J15), the remaining pins are spares. Alternatively separate pin headers | [SL 2X40G 2,54](https://www.reichelt.de/2x40pol-stiftleiste-gerade-rm-2-54-sl-2x40g-2-54-p19498.html) | 2 x [61301021121](https://www.mouser.com/c/?q=61301021121),<br>[61300821121](https://www.mouser.com/c/?q=61300821121),<br>[61301621121](https://www.mouser.com/c/?q=61301621121)
Cables | 1 | Ribbon cable, 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split for smaller connectors | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2 id="programming-the-pic">  Programming the PIC </h2></dt>
  <dd>
    <p class="DESC">The PIC microcontroller needs a firmware, at least the:
</p><ul class="DESC">
  <li>Primary Bootstrap loader
  </li><li>MIOS (which also includes the secondary bootstrap loader)
  </li><li>MIOS Application
</li></ul>
<p class="DESC">Today (anno 2015) it became difficult to DIY a PIC programming device, since historic programmer solutions rely on a RS232 (such as <a href="mbhp_jdm.html">MBHP_JDM</a>) or LPT port (such as <a href="mbhp_burner.html">MBHP_BURNER</a>), which isn't available on modern PCs anymore. There are USB based solutions, but they are not straightforward to build and error prone.</p>
<p class="DESC">Therefore here an updated list of recommended options:
</p><ul class="CL">
  <li>buy a pre-programmed PIC from <a href="https://modularaddict.com/shop-by-brand/midibox-ucapps-de" target="_blank">SmashTV</a> or <a href="https://www.mikes-elektronikseite.de/" target="_blank">Mike</a>
  </li><li>contact TK (the author of this page) in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum via PM</a> (higher lead time of up to 1 month, but can program the PIC + install MIOS and the application)
  </li><li>buy a PICkist2 (clone). See also <a href="mios_bootstrap_experts.html" target="_blank">this page</a>. But this option only makes sense if you plan to program multiple PICs in future.
</li></ul>
<p class="DESC">Typically the bootloader will be programmed into the PIC. Thereafter MIOS and the MIOS application have to be installed via <a href="mios_studio.html">MIOS Studio</a>. See also <a href="mios_bootstrap_newbies.html">this page</a> for more informations. This requires a reliable MIDI interface, in best case one of the interfaces listed <a href="https://www.midibox.org/dokuwiki/doku.php?id=midi_interface_whitelist" target="_blank">Whitelist</a> and none of the <a href="https://www.midibox.org/dokuwiki/doku.php?id=midi_interface_blacklist" target="_blank">Blacklist</a>!</p>
<p class="DESC">For those who find this too scary: consider to build one of the more modern core modules (such as <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a>) which come with an integrated programmer, and can be updated via USB MIDI. Or contact TK in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum via PM</a> (higher lead time of up to 1 month, but can program the PIC + install MIOS and the application based on your request).
  </p></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_core_v3_1.jpg" width="280" height="358" alt="Start with soldering the 4 bridges which save you from creating a 2-layer board."> | Start with soldering the 4 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)<br>The 1k resistor R12 should also be soldered very early, because it will be covered by the 40 pin socket later.
<img src="mbhp/mbhp_core_v3_2.jpg" width="280" height="366" alt="Start with mounting the parts."> | Start with mounting the parts.<br>Please keep in mind, that for the electrolytic caps C5 and C4, for the diode D1, for the transistor T1 and for the two ICs (PIC and optocoupler) you have to take the polarity into account. If you are unsure, just compare the schematic, or open the .brd file with Eagle.
<img src="mbhp/mbhp_core_v3_3.jpg" width="280" height="341" alt="The 7805 can be bended a little like shown at this picture."> | The 7805 can be bended a little like shown at this picture. This is required, if you are using a DIL plug for the LCD socket J8
<img src="mbhp/mbhp_core_v3_4.jpg" width="280" height="353" alt="Two isolated cables have to be added at the bottom of the PCB (see also quickview)."> | Two isolated cables have to be added at the bottom of the PCB (see also <a href="mbhp/mbhp_core_v3.gif">quickview</a>). They are only required by special modules (e.g. IIC devices, SID module). So long you are sure, that the uploaded programs will never access such devices, then you can left these bridges out.
<img src="mbhp/mbhp_core_v3_5.jpg" width="280" height="288" alt="Apply power to the module after all parts except the PIC and the optocoupler are mounted."> | Apply power to the module after all parts except the PIC and the optocoupler are mounted. Check the voltage levels between the most important pins with a multimeter (analog or digital doesn't matter) before plugging the PIC and the 6N138 into the socket:<br> IC1:MCLR(1) - IC1:Vss(12) = 5V<br> IC1:Vdd(11) - IC1:Vss(12) = 5V<br> IC1:Vdd(32) - IC1:Vss(31) = 5V<br> IC2(8) - IC2:(5) = 5V
<img src="mbhp/mbhp_core_v3_6.jpg" width="280" height="363" alt="A picture of a finished board - you will notice some differences between this and the other core modules at my website, this..."> | A picture of a finished board - you will notice some differences between this and the other core modules at my website, this is because I've built a lot of variations in the meantime.<br>The picture shows the latest version.<br> The next step is to <a href="mios_bootstrap.html">upload MIOS</a>, and if this doesn't work, to <a href="howto_debug_midi.html">troubleshoot your MIDI connections</a>.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Cable Soldering Addendum (due to requests)</h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/cable_soldering1.jpg" width="320" height="250" alt="first cut the cable ends with a cutter"> | first cut the cable ends with a cutter
<img src="mbhp/cable_soldering2.jpg" width="320" height="250" alt="the cable ends should be tinned to ensure proper junctions"> | the cable ends should be tinned to ensure proper junctions
<img src="mbhp/cable_soldering3.jpg" width="320" height="250" alt="also the connectors should be tinned"> | also the connectors should be tinned
<img src="mbhp/cable_soldering4.jpg" width="320" height="250" alt="now you can solder the cables to the connectors very easily without additional tin"> | now you can solder the cables to the connectors very easily without additional tin
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Premade PCB </h2></dt>
   <dd>
   <p class="INFO">Thanks to Tim aka. SmashTV for creating the PCB layout. Premade MBHP_CORE_V3 PCBs are available at <a href="https://modularaddict.com/core8-pcb-midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.
  </p></dd>
</dl>

<!-- FOOTER -->
