<!-- HEADER 3 MBHP MF_NG Module -->

# MIDIbox Hardware Platform, Motorfader NG Module

The MF_NG module is the successor of the [MBHP_MF](mbhp_mf.html) module and has following design targets:
- find a solution to handle high-quality faders like Alps K faders with "coreless" motors
- find a solution for [MBHP_CORE_LPC17](mbhp_core_lpc17.html) which doesn't deliver stable enough ADC conversion results due to the reduced 3.3V voltage range
- find a solution for [MBHP_CORE_LPC17](mbhp_core_lpc17.html) which cannot handle touch sensors properly without heavy CPU load (resp. without an additional external device or microcontroller)
- find a solution which is compatible with PIC based projects for best usability
- find a solution which is DIY friendly and doesn't require additional gear for something which isn't part of the MBHP yet
- find a solution which can be easily tested and troubleshooted (no need to learn new processes)

And this module is the result:
<div><img class="full" src="mbhp/mbhp_mf_ng_final1.jpg" width="800" height="600"></div>

- a dedicated PIC controller controls the motorfaders directly.
- the firmware can be updated via MIDI!
- motorfaders are accessed via MIDI - this allows standalone usage, cascading (to chain multiple modules), and the re-use of existing infrastructure such as [MIOS](mios.html), [MIOS Studio](mios_studio.html) and [MIOS Bootloader](mios_bootstrap.html)
- the module can either be connected to a PC directly, or controlled from a second PIC or STM32 or LPC17 (note that [MBHP_CORE_LPC17](mbhp_core_lpc17.html) has a third and even a fourth MIDI IO port at TTL level so that the available two MIDI IO pairs are still free)
- native support of various protocols (e.g. PitchBender, CCs, even Logic Control and Mackie Control Emulation)
- support for 8 touch sensors
- instead of TC4427 I'm using L293D now - not at least because of the integrated diodes.
- due to the direct motor control connections, the PIC is now able to generate PWM with 50 uS steps for improved motor speed control while a motor is moved
- since the firmware is dedicated for this task, there was enough memory free to integrate advanced features, such as runtime-calibration and motor position tracing which are supported by [MIOS Studio](mios_studio.html):

<div><img src="http://www.ucapps.de/mbhp/mbhp_mf_v3_calib.png" width="702" height="680"></div>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_MF_NG</i> | <a href="mbhp/mbhp_mf_ng.pdf">mbhp_mf_ng.pdf</a> | <a href="mbhp/mbhp_mf_ng_v1.brd">mbhp_mf_ng_v1.brd</a> | <a href="mbhp/mbhp_mf_ng.png">mbhp_mf_ng.png</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Firmware
! File | Size | Description
<a href="mbhp/mbhp_mf_ng_v1_005.zip">mbhp_mf_ng_v1_005.zip</a> | 49k | This package contains the precompiled MIOS application and the source code for PIC18F452<br> Please <a href="mios_bootstrap_newbies.html">install</a> <a href="mios_download.html">MIOS</a> before downloading this app via <a href="mios_studio.html">MIOS Studio</a>!
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<a href="mbhp/MF_NG_connection_diagram.pdf">MF_NG_connection_diagram.pdf</a> | 406k | Connection Diagram for ALPS RASON11M9 faders
<!-- /TABLE -->
</dd>
</dd></dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one MBHP_MF_NG module, without the motorfaders. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
<p class="DESC">Note that a new PIC is empty: the <a href="mios_bootstrap.html">MIOS Bootloader</a> has to be programmed before it can be used, or you buy a pre-programmed one. See <a href="mbhp_core.html#programming-the-pic">Programming the PIC</a>.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# Components
IC1-IC4 | 4 | L293D motor driver, DIP-16 package (e.g. Texas Instruments L293DNE) | [L 293 D NE](https://www.reichelt.com/de/en/shop/product/motor_driver_4-fold_dip-16-233017) | [L293DNE](https://www.mouser.com/ProductDetail/Texas-Instruments/L293DNE?qs=ZA235jQDfbp%2Fp7f5ThcsUA%3D%3D)
IC5 | 1 | PIC18F452-I/P, DIP-40 package | [PIC 18F452-I/P](https://www.reichelt.com/de/en/8-bit-picmicro-microcontroller-32-kb-40-mhz-dip-40-pic-18f452-i-p-p58077.html) | [PIC18F452-I/P](https://www.mouser.com/ProductDetail/Microchip-Technology/PIC18F452-I-P/?qs=huzeVNXgovVccIn1hiWGAA%3D%3D)
for IC5 | 1 | IC socket, 40 pins (DIP-40) | [GS 40](https://www.reichelt.com/de/en/ic-socket-40-pin-double-spring-contact-gs-40-p8224.html) | [4840-6000-CP](https://www.mouser.com/c/?q=4840-6000-CP)
IC6 | 1 | 74HC165, DIP-16 package (e.g. Texas Instruments SN74HC165N) | [74HC 165](https://www.reichelt.com/de/en/8bit-piso-shift-regis--74hc-165-p3155.html) | [SN74HC165N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC165N?qs=bvpNxolhIUPhyI98TAZx%2Fg%3D%3D)
for IC1-IC4, IC6 | 5 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
IC7 | 1 | LM317 adjustable voltage regulator, TO-220 | [LM 317-220](https://www.reichelt.com/de/en/voltage-regulator-to-220-dual-gauge-lm-317-220-p10458.html) | [LM317T](https://www.mouser.com/ProductDetail/STMicroelectronics/LM317T?qs=swDD%2BF%2Bps7c8uLyY%2B3mJJw%3D%3D)
IC8 | 1 | 7805 voltage regulator, 5V, TO-220 | [L 7805 CV](https://www.reichelt.com/de/en/voltage-regulator-fixed-5-v-1-5a-4-to-220-l-7805-cv-p200897.html) | [L7805CV](https://www.mouser.com/ProductDetail/STMicroelectronics/L7805CV/?qs=9NrABl3fj/qplZAHiYUxWg%3D%3D)
IC9 | 1 | 6N138 optocoupler, DIP-8 package | [6N 138](https://www.reichelt.com/de/en/optocoupler-6n-138-p2859.html) | [6N138](https://www.mouser.com/ProductDetail/Lite-On/6N138?qs=PByDJ0nQNwrHY388gp7wNw%3D%3D)
for IC9 | 1 | IC socket, 8 pins (DIP-8) | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
Q1 | 1 | 10 MHz crystal, parallel resonant (parallel cut), HC49 package | [10,0000-HC49U-S](https://www.reichelt.com/de/en/shop/product/quartz_10_000000_mhz_-30_ppm_32pf_hc-49us-32846) | [ABL-10.000MHZ-B2](https://www.mouser.com/ProductDetail/ABRACON/ABL-10.000MHZ-B2?qs=aMAwYrhw3fiMCgsGHQrIOQ%3D%3D)
X1 | 1 | Bridge rectifier, 100V, 1.5A, round package | [B80C2000RUND](https://www.reichelt.com/de/en/round-rectifier-w02-b80c2000rund-p4667.html) | [W04G-E4/51](https://www.mouser.com/en/ProductDetail/Vishay-Semiconductors/W04G-E4-51?qs=D6r9GjgEnNO6smGLjWlqbg%3D%3D)
D1 | 1 | 1N4148 diode | [1N 4148](https://www.reichelt.com/de/en/shop/product/switching_diode_100_v_150_ma_do-35-1730) | [1N4148](https://www.mouser.com/ProductDetail/onsemi/1N4148?qs=i4Fj9T%2FoRm8RMUhj5DeFQg%3D%3D)
D2 | 1 | 1N4002 diode | [1N 4002](https://www.reichelt.com/rectifier-diode-do41-100-v-1-a-1n-4002-p1724.html) | [1N4002](https://www.mouser.com/c/?q=1N4002)
STATUS | 1 | LED 3 mm, green | [LED 3MM GN](https://www.reichelt.com/de/en/shop/product/led_3_mm_wired_green_74_mcd_38_-10227) | [WP710A10LGD](https://www.mouser.com/c/?q=WP710A10LGD)
C1, C2 | 2 | Ceramic capacitor 33 pF, 2.5 mm pitch | [KERKO 33P](https://www.reichelt.com/de/en/shop/product/ceramic_capacitor_33_p-9290) | [K330J15C0GF5TL2](https://www.mouser.com/c/?q=K330J15C0GF5TL2)
C7, C8, C9, C21, C23, C25 | 6 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
C22, C24 | 2 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
C20 | 1 | Electrolytic capacitor 2200 uF, 25V, radial, 5 mm pitch | [RD1E228M12025PL](https://www.reichelt.com/de/en/shop/product/elko_radial_2200_f_25_v_105_c_12_x_25_mm_rm_5_0_ammo-329853) | [UVR1E222MHD](https://www.mouser.com/ProductDetail/Nichicon/UVR1E222MHD?qs=MMMxkvZ6lUJUFVOs3nuZRQ%3D%3D)
R1 | 1 | Resistor 100 Ohm, 1/4W | [1/4W 100](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-100-ohms-1-4w-100-p1336.html) | [CFR-25JB-52-100R](https://www.mouser.com/ProductDetail/YAGEO/CFR-25JB-52-100R?qs=oypCK0zG326FyEspvm4iyg%3D%3D)
R7, R8, R11 | 3 | Resistor 220 Ohm, 1/4W | [1/4W 220](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_220_ohm-1382) | [CFR-25JB-52-220R](https://www.mouser.com/c/?q=CFR-25JB-52-220R)
R20 | 1 | Resistor 240 Ohm, 1/4W | [1/4W 240](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_240_ohm-1386) | [CFR-25JB-52-240R](https://www.mouser.com/c/?q=CFR-25JB-52-240R)
R4, R21 | 2 | Resistor 470 Ohm, 1/4W | [1/4W 470](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-470-ohm-1-4w-470-p1432.html) | [CFR-25JB-52-470R](https://www.mouser.com/ProductDetail/YAGEO/CFR-25JB-52-470R?qs=oypCK0zG326IJod0wvnCOg%3D%3D)
R2, R6 | 2 | Resistor 1k, 1/4W | [1/4W 1,0K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_0_kilo-ohms-1315) | [CFR-25JB-52-1K](https://www.mouser.com/c/?q=CFR-25JB-52-1K)
R5 | 1 | Resistor 4.7k, 1/4W | [1/4W 4,7K](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-4-7-kohm-1-4w-4-7k-p1425.html) | [CFR-25JB-52-4K7](https://www.mouser.com/ProductDetail/Yageo/CFR-25JB-52-4K7?qs=oypCK0zG3252T%2FvSUvCH9g%3D%3D)
R3, R22 | 2 | Resistor 10k, 1/4W | [1/4W 10K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_10_kilo-ohms-1338) | [CFR-25JB-52-10K](https://www.mouser.com/en/ProductDetail/YAGEO/CFR-25JB-52-10K?qs=oypCK0zG32646UD7yHncYg%3D%3D)
R12-R15, R16-R19 | 2 | Resistor array 4 x 47k, SIL-5 (5 pins, pin 1 is the common pin) | [SIL 5-4 47K](https://www.reichelt.com/resistor-network-4-res-5-pin-47-k-x2126--sil-5-4-47k-p17711.html) | [4605X-101-473LF](https://www.mouser.com/c/?q=4605X-101-473LF)
P1 | 1 | Trimpot 1k, 6 mm, horizontal (Piher PT6KV) | [PT 6-L 1,0K](https://www.reichelt.com/de/en/setting-potentiometer-horizontal-6mm-1-0-k-ohm-pt-6-l-1-0k-p14979.html) | [PT6KV-102A2020](https://www.mouser.com/c/?q=PT6KV-102A2020)
# Connectors and cables
J12, J13 | 2 | MIDI socket: DIN socket, 5 pins (180 degrees), right angle, PCB mounting | [MABP 5S](https://www.reichelt.com/de/en/din-socket-5-pin-semi-circular-printed-version-mabp-5s-p11178.html) | [KCDX-5S-N](https://www.mouser.com/ProductDetail/Kycon/KCDX-5S-N/?qs=uMQTibCNu0QKDGeRAj6hLg%3D%3D)
J2, J14 | 2 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J1, J3-J11 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut it into 8 pieces with 2 pins (J3-J10), 1 piece with 2 pins (J1) and 1 piece with 4 pins (J11), the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
J2, J14 | 2 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
Cables | 1 | Ribbon cable, 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split for smaller connectors | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

More informations (e.g. recommended motor voltages and fader comparison) will follow soon.

<a href="https://forum.midibox.org/t/upcoming-mbhp-mf-ng-module/14832" target="_blank">Link to Forum Thread</a>
<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">Thank-you goes to SmashTV who created the PCB layout. PCBs are available in <a href="https://modularaddict.com/mf-motorfader-ng-pcb-midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.
  </p></dd>
</dl>

<!-- FOOTER -->
