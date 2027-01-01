<!-- HEADER 3 MBHP_AINSER8 Module -->

# MIDIbox Hardware Platform, AINSER8 Module

<div><img class="full" src="mbhp/mbhp_ainser8.jpg" width="550" height="464"></div>

MBHP_AINSER8 is a reduced version of the [MBHP_AINSER64](mbhp_ainser64.html) module without 1-to-8 multiplexers and on-board VR, and only supported by [MIOS32](mios.html)!

It is based on the 8-channel ADC MCP3208 from <a href="https://www.microchip.com" target="_blank">Microchip</a>. It can be used to scan pots and/or faders with 12bit resolution between 0 and 5V.

The accuracy and especially the signal/noise ratio is much better compared to the internal ADCs of STM32 or LPC17 for insignificantly higher costs (+ 3 EUR).

Another advantage is the improved scalability. While with the previous [MBHP_AIN](mbhp_ain.html) module the maximum number of scannable inputs was limited by the number of on-chip ADC channels, the new approach allows to access multiple MBHP_AINSER64 and MBHP_AINSER8 modules from the same microcontroller.

The ADC is accessed via SPI (e.g. J19 of the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) or [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module).

Multiple MBHP_AINSER8 (or MBHP_AINSER64) modules are connected to J19 in parallel, and accessed by strobing dedicated chip select lines. J19 provides two chip selects (called "RC1" and "RC2"), if more modules should be scanned, common IO pins could be used for the same purpose (e.g. available at J5). To programmers: alternatively, AINSER\* modules could be chained, or a 3-to-8 MUX could be used for accessing 8 modules via 3 IO pins of the microcontroller.

Accuracy: if directly powered from the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module, values are jittering by ca. +/-1..2 LSBs (for comparison: the on-chip ADCs of STM32 and LPC17 are jittering by at least +/- 16). Accordingly, the effective resolution which can be used for MIDI controller purposes is 10 bit. Such a high resolution is especially useful for PitchBender and NRPN messages.

Powering the module via USB (provided at J19 by the core module) is sufficient. It's recommended to use a "selfpowered" USB Hub like <a href="https://www.reichelt.de/de/de/shop/produkt/digitus_usb_2_0_4-port_schwarz_alu_inkl_nt-118151" target="_blank">this one from Reichelt</a>. It also decouples the power from the (noisy) PC supply, and allows to run the MIDIbox without a PC connection.
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_AINSER8_V1</i> | <a href="mbhp/mbhp_ainser8.pdf">mbhp_ainser8.pdf</a> | <a href="mbhp/mbhp_ainser8_v1.brd">mbhp_ainser8_v1.brd</a> | <a href="mbhp/mbhp_ainser8_v1.png">mbhp_ainser8_v1.png</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<a href="mbhp/mbhp_ainser8_interconnections.pdf">mbhp_ainser8_interconnections.pdf</a> | 18k | Interconnection diagram between MBHP_CORE_LPC17 and two MBHP_AINSER8 modules
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the AINSER64 module:
  <dd></dd></p>
<!-- TABLE pins -->
! Name | No. of pins | Description
J2 | 10 | Serial input which is usually connected to J19 of the MBHP_CORE_LPC17 or MBHP_CORE_STM32F4 module.<br>
J3 | 10 | Serial output which could be used to chain multiple MBHP_AINSER* modules.<br> <b>Please note: the standard AINSER driver for MIOS32 doesn't support this method!</b> Instead it expects that multiple modules are connected to J19 in parallel, and that they are using dedicated chip select lines (selected via jumper J4)!
J4 | 3 | A jumper has to be connected to this port to select the first or second chip select line of J2 for accessing the ADC.
J6 | 10 | 8 analog inputs and 5V (=Vd) / Ground (=Vs) connections.<br> <b>Please note:</b> all unused analog inputs have to be clamped to ground (Vss), otherwise your MIDIbox will send out a lot of random MIDI events!
<!-- /TABLE -->
</dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one AINSER8 module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
<p class="DESC">In addition you need up to 8 pots or faders, linear, with a value between 1k and 10k (no logarithmic pots, which are mostly intended for audio).</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
IC1 | 1 | MCP3208, 12bit ADC, DIP-16 package (Microchip MCP3208-CI/P) | [MCP 3208-CI/P](https://www.reichelt.com/de/en/shop/product/12-bit_serial_a_d_converter_8-channel_2_7v_spi_dip-16-90079) | [MCP3208-CI/P](https://www.mouser.com/ProductDetail/Microchip-Technology/MCP3208-CI-P?qs=9y3LFqDLL8IuAGJEebQX9g%3D%3D)
for IC1 | 1 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C4, C6 | 2 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
C5 | 1 | Electrolytic capacitor 10 uF, 16V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
R1 | 1 | Resistor 10 Ohm, 1/4W | [1/4W 10](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_10_ohms-1335) | [CFR-25JT-52-10R](https://www.mouser.com/en/ProductDetail/YAGEO/CFR-25JT-52-10R?qs=KUIzHt%2Fe91kMrs61ISDNWw%3D%3D)
R4 | 1 | Resistor 470 Ohm, 1/4W | [1/4W 470](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-470-ohm-1-4w-470-p1432.html) | [CFR-25JB-52-470R](https://www.mouser.com/ProductDetail/YAGEO/CFR-25JB-52-470R?qs=oypCK0zG326IJod0wvnCOg%3D%3D)
Supply | 1 | LED 3 mm, red | [LED 3MM ST RT](https://www.reichelt.com/de/en/led-3-mm-standard-red-led-3mm-st-rt-p6828.html) | [WP710A10LID](https://www.mouser.com/c/?q=WP710A10LID)
J2, J3, J6 | 3 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J4 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut off 1 piece with 3 pins, the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
for J4 | 1 | Jumper, 2.54 mm pitch | [JUMPER 2,54GL RT](https://www.reichelt.com/de/en/shop/product/jumper_red_with_lug-9018) | [M7567-05](https://www.mouser.com/c/?q=M7567-05)
Cables | 3 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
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
<img src="mbhp/mbhp_ainser8.jpg" width="280" height="236" alt="Solder following components: R1 = 10 Ohm C4, C6 = 100 nF C5 = 10 uF (check the polarity!) Red &quot;Supply&quot; LED..."> | Solder following components: <ul class="CL"> <li>R1 = 10 Ohm </li><li>C4, C6 = 100 nF </li><li>C5 = 10 uF (check the polarity!) </li><li>Red "Supply" LED (polarity! Long leg is + (Anode)), it shows to the 470 Ohm resistor </li><li>the 16 pin socket for the MCP3208 </li><li>the three 2x5 DIL headers J2, J3 and J6 </li><li>the 3-pin SIL header J4 for chip select </li></ul> Important: the jumper have to be stuffed to get the module working!<br> Usually J4 selects Chip Select line 1.<br>
<img src="mbhp/mbhp_ainser8_2.jpg" width="280" height="225" alt="Finally connect your finished AINSER64 module to J19 of the core module with a ribbon cable."> | Finally connect your finished AINSER64 module to J19 of the core module with a ribbon cable.<br> This can be done during runtime ("hot plug&amp;play"), a reboot isn't required.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Testing</h2></dt>
  <dd>
<p class="DESC">After J2 of the AINSER8 module has been connected to J19 of the core module, the red "supply" LED should turn on. If it stays off, check the voltage between the Vs and Vd pin of J2 with a multimeter, it should be ca. 5V. Yes: check that the LED has been soldered with the right polarity (the long leg is anode and should be soldered with the pin which is marked with + and should show to the 470 Ohm resistor).</p>
<p class="DESC">Sidenote (for the case this isn't obvious to you): the outer pins of a pot have to be connected to +5V (Vd) and Ground (Vs) - this voltage is available at the J6 port. The middle pin of the pot has to be connected to one of the A0/A1/...A7 pins of J6.</p>
<p class="DESC">Please keep also in mind that all unusued analog inputs have to be clamped to ground, otherwise the application will flood the MIDI monitor with random CC values!</p>
<p class="DESC">The next step is to upload an application for testing the analog inputs. At the <a href="mios32_download.html">MIOS32 Download Page</a> you will also find a diagnosis application which measures the jitter for each analog input. It allows to check the quality of the power supply that you are using. After the upload of "ainser_jitter_mon" the MIOS Terminal will periodically output the minimum and maximum value which has been converted in between 1 second (1000 samples) + the difference (-> the jitter):
</p><p></p><div><img src="mbhp/mbhp_ainser64_jittermon.png" width="802" height="456"></div>
<p class="DESC">Although this application has been originally developed for the <a href="mbhp_ainser64.html">MBHP_AINSER64</a> module, it can also be used for MBHP_AINSER8.<br>
Most important terminal commands:
</p><ul class="CL">
  <li><i>check_module:</i> type "check_module 1" to check the first module, or "check_module 2" to check the second module
  </li><li><i>check_mux:</i> type "check_mux 1" ... "check_mux 8" to select the analog input pin (and *not* a multiplexer):<br>
1=J6.A0, 2=J6.A1, 3=J6.A2, 4=J6.A3, 5=J6.A4, 6=J6.A5, 7=J6.A6, 8=J6.A7
  </li><li><i>help:</i> to display all available commands
  </li></ul></dd>
</dl>

<!-- FOOTER -->
