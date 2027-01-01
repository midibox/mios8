<!-- HEADER 3 MBHP SID Module -->

# MIDIbox Hardware Platform, SID Module

<div><img class="full" src="mbhp/mbhp_sid_v3.jpg" width="550" height="388"></div>

More informations regarding the SID module can be read on the [MIDIbox SID](midibox_sid.html) page, here just only the technical informations are listed.

Unlike the common SID synthesizer implementations I decided to connect the SID with a serial link to port J10 of the [Core](mbhp_core.html) module via shiftregisters. The latency for every access is below 50 uS, so differences to a parallel bus connection cannot be regognized. The advantage of this method is an easier handling for the (still) unexperienced user and the high reliability.

The module requires a second power supply which delivers clean and stable 12V for the audio section of the 6581 chip. The current drain is below 100 mA, so the smaller "lite"-version of the 7812, the 78L12 can be optionally used as voltage regulator. If you plan to utilise a 8580 instead of the 6581, 9V are required instead - so replace the 78L12 by a 78L09 (or 7809...) in that case. Note that the original C=64 power supply unit can be used for the SID module, although it only delivers 9V AC - the 5V DC which is are also delivered this PSU shifts the voltage to 14V (see schematics below). If you don't want to use the C64 PSU, you can power both modules with the same transformer or wallwart for both modules. 14-15V AC (!!!before!!! the regulation unit) are required for a good and noiseless sound.

The SID has to be clocked at 1 MHz. As clock source **the PWM output of the PIC has to be used (Core::J7:SO/PIC Pin #17)**. The usage of the oscillator found in older pictures is not recommended anymore, since it can lead to problems (details are described in <a href="https://forum.midibox.org/t/harrgggg-how-do-i-convert-the-mios-hex-to-mios-syx-without-perls-script/7306" target="_blank">this forum article</a>).\
Note that only the redesigned layout of the MBHP_SID module provides a terminal for this connection. If you've built a module based on the \_v2 layout, you need to solder an additional cable between the CLK input of the SID and Core::J7:SO/PIC Pin #17.

An Audio Out and In can be found on the module. The function of the small transistor behind the SID Output isn't to amplify the signal, but to save the SID chip from any damage - so, never bypass this protection! If you are not able to find a BC547, just take any other "general purpose NPN" transistor - take care for the pinning! The SID also provides an Audio IN which allows external audio signals to be mixed with the SID output and to be processed through the 12db multimode filter.

The two caps between Pin 1/2 and 3/4 of the SID are required for the filter. The ideal values may differ with the SID version you are using, so it's possibly a good idea not only to purchase the recommended 470 pF caps for 6581, 22nF caps for 8580 (which have been taken from the original schematics), but also some other pairs: 1nF, 2.2nF, 4.7nF, 6.8nF - just to check for any better results.

The printed circuit board has been designed in a way which allows to stack CORE and SID module, so that both boards don't require much more place than a cigarette packet (just for the case that you plan to use multiple modules for a stereo or quattro SID system :)

If you are interested: here an <a href="https://web.archive.org/web/20100407043035/http://interview.sonikmatter.com/data/bob_yannes.php" target="_blank">Interview with Bob Yannes (old copy from archive.org)</a> who created the SID chip 20 years ago and later co-founded the synthesizer company Ensoniq can be found.
<dl>
   <dt><h2>  MBHP_SID_V2 </h2></dt>
   <dd>
<p class="DESC">In the meantime, the SID module has reached it's third version. There are some minor improvements in the circuit and layout. However, the old modules can still be used. For the convenience of users who haven't populated an old board yet, a <a href="mbhp_sid_old.html">special webpage</a> has been created which contains the old documentation.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_SID_V3</i> | <a href="mbhp/mbhp_sid_v3.pdf">mbhp_sid_v3.pdf</a> | <a href="mbhp/mbhp_sid_v3.brd">mbhp_sid_v3.brd</a> | <a href="mbhp/mbhp_sid_v3.gif">mbhp_sid_v3.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<a href="mbhp/mbhp_sid_c64_psu.pdf">mbhp_sid_c64_psu.pdf</a> | 5k | How to connect the C64 power supply unit with the core and SID module
<a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">mbhp_4xsid_c64_psu_optimized.pdf</a> | 5k | How to connect the C64 power supply unit to <a href="midibox_sid_csB.html">MIDIbox SID V1 CS Step B</a> (optimized version for best signal/noise ratio)
<a href="mbhp/mbhp_8xsid_c64_psu_optimized.pdf">mbhp_8xsid_c64_psu_optimized.pdf</a> | 5k | Same for MIDIbox SID V2 (stereo SIDs, optimized version for best signal/noise ratio)
<a href="https://www.waitingforfriday.com/index.php/Commodore_SID_6581_Datasheet" target="_blank">Commodore_SID_6581_Datasheet</a> | LINK | Link to 6581 datasheet. It has been reproduced by Simon Inns based on an original copy and is much better readable than PDF files that you can find in the net.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the SID module:</p>
  <dd>
<!-- TABLE pins -->
! Name | No. of pins | Description
J1 | 2 | Connection to the powersupply. Either the output of a 15V transformer, or a wall adapter can be used. 100 mA is recommended. AC or DC doesn't matter, since the rectifier behind J1 converts to DC anyhow. Also the polarity has not to be taken into account.
J2 | 8 | J2 supplies the SID module with 5V from the core module and receives the serial signals. Please note that for best signal-noise ratio, it makes sense to connect the +5V/Ground pins directly to J2 of the core module like shown in these schematics: <a href="mbhp/mbhp_sid_c64_psu.pdf">mbhp_sid_c64_psu.pdf</a> and <a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">mbhp_4xsid_c64_psu_optimized.pdf</a> .
J3 | 2 | The Audio Out of the SID module (see description above).
J4 | 2 | The Audio In of the SID module (see description above).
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
IC1 | 6581 or 8580 | The famous SID, which unfortunately has been discontinued, but can be cannibalized from any C64. If you don't already own a C64 homecomputer, you will possibly find one on the fleamarket or at <a href="https://www.ebay.com" target="_blank">EBay</a> for some bucks :-)<br>Personally I prefer the 8580 because of the better filter capabilities!
IC2/IC3 | 74HC595 | Serial output registers for the reset, address and data inputs of the SID.
R2 | 1k | This source resistor is required for the open-drain output of the SID.
all others | see schematic | see schematic
DIL | SOCKETS | Don't forget to buy sockets for the shift registers. 1*28 DIL and 2 * 16 pin DIL sockets are required.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one MBHP_SID_V3 module. The 15V power supply and the audio jacks are not listed. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
<p class="DESC">The voltage regulator and the two filter caps C1 and C2 depend on the SID version. Use 22 nF for the 8580: 6.8 nF (see the label on the board) is possible as well, but the filters sound better with 22 nF. The board is made for a regulator in TO-220 package. The smaller 78L12 or 78L09 (TO-92) can be used as well, but their outer pins are exchanged, so that they have to be mounted the other way round.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# For 6581
IC1 | 1 | SID 6581. Not produced anymore, take it from an old C64 | - | -
IC4 | 1 | 7812 voltage regulator, 12V, TO-220 | [L7812CV STM](https://www.reichelt.com/de/en/voltage-regulator-fixed-12-v-1-5a-4-to-220-l7812cv-stm-p216569.html) | [L7812CV](https://www.mouser.com/en/ProductDetail/STMicroelectronics/L7812CV?qs=5Uvc6lfWVJzVGZQZmBynyg%3D%3D)
C1, C2 | 2 | Film capacitor 470 pF, 2.5 mm pitch | [FKP02-100 470P](https://www.reichelt.com/de/en/shop/product/fkp02_pp_pulse_capacitor_470_pf_10_100_vdc_rm_2_5-172384) | [FKP0D004700B00KSSD](https://www.mouser.com/c/?q=FKP0D004700B00KSSD)
# For 8580 or 6582
IC1 | 1 | SID 8580 or 6582. Not produced anymore, take the 8580 from a newer C64 | - | -
IC4 | 1 | 7809 voltage regulator, 9V, TO-220 | [MC 7809 CTG](https://www.reichelt.com/de/en/linear-voltage-regulator-9v-to-220-mc-7809-ctg-p188902.html) | [MC7809CTG](https://www.mouser.com/c/?q=MC7809CTG)
C1, C2 | 2 | Film capacitor 22 nF, 2.5 mm pitch | [MKS02-63 22N](https://www.reichelt.com/de/en/shop/product/mks02_pet_capacitor_22_nf_10_63_vdc_rm_2_5-12320) | [MKS0C022200B00KSSD](https://www.mouser.com/c/?q=MKS0C022200B00KSSD)
# Components for both versions
for IC1 | 1 | IC socket, 28 pins (DIP-28, 15.24 mm row spacing) | [GS 28](https://www.reichelt.com/de/en/shop/product/ic_socket_28-pin_double_spring_contact-8220) | [4828-6000-CP](https://www.mouser.com/c/?q=4828-6000-CP)
IC2, IC3 | 2 | 74HC595, DIP-16 package (e.g. Texas Instruments SN74HC595N) | [74HC 595](https://www.reichelt.com/de/en/shop/product/shift_register_3-state_output_2_6_v_dil-16-3269) | [SN74HC595N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC595N?qs=IEl3ej0IqwBTHkYa8XPoMQ%3D%3D)
for IC2, IC3 | 2 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
T1 | 1 | BC547 transistor, TO-92. Alternatively 2N3904, but note that the outer pins (E and C) are exchanged, so that it has to be mounted the other way round | [BC 547C](https://www.reichelt.com/de/en/npn-to-92-transistor-45-v-0-1-a-0-5-w-bc-547c-p5007.html) | [BC547CTA](https://www.mouser.com/c/?q=BC547CTA)
X1 | 1 | Bridge rectifier, 80V, 0.8A or more, round package | [B80C800G VIS](https://www.reichelt.com/de/en/shop/product/bridge_rectifier_round_80_vrms_0_9_a_tht-219411) | [W04G-E4/51](https://www.mouser.com/en/ProductDetail/Vishay-Semiconductors/W04G-E4-51?qs=D6r9GjgEnNO6smGLjWlqbg%3D%3D)
C4 | 1 | Ceramic capacitor 470 pF, 2.5 mm pitch | [KERKO 470P](https://www.reichelt.com/de/en/ceramic-capacitor-470-p-kerko-470p-p9295.html) | [K471J15C0GF5TL2](https://www.mouser.com/c/?q=K471J15C0GF5TL2)
C3, C7 | 2 | Ceramic capacitor 1 nF, 2.5 mm pitch | [KERKO 1,0N](https://www.reichelt.com/de/en/ceramic-capacitor-1-0-n-kerko-1-0n-p9257.html) | [K102K15X7RF5TL2](https://www.mouser.com/c/?q=K102K15X7RF5TL2)
C8, C12, C13, C14 | 4 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
C10 | 1 | Film capacitor 330 nF, 63V, 5 mm pitch | [MKS2-63 330N](https://www.reichelt.com/de/en/shop/product/mks2_pet_capacitor_330_nf_5_63_vdc_rm_5-12355) | [MKS2C033301C00KSSD](https://www.mouser.com/c/?q=MKS2C033301C00KSSD)
C6 | 1 | Electrolytic capacitor 1 uF, 50V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 1/63](https://www.reichelt.com/de/en/electrolytic-capacitor-5-x-11-mm-spacing-2-0-mm-rad-1-63-p15096.html) | [UVR1H010MDD](https://www.mouser.com/c/?q=UVR1H010MDD)
C5, C11 | 2 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
C9 | 1 | Electrolytic capacitor 2200 uF, <b>25V</b>, radial, 5 mm pitch | [RD1E228M12025PL](https://www.reichelt.com/de/en/shop/product/elko_radial_2200_f_25_v_105_c_12_x_25_mm_rm_5_0_ammo-329853) | [UVR1E222MHD](https://www.mouser.com/ProductDetail/Nichicon/UVR1E222MHD?qs=MMMxkvZ6lUJUFVOs3nuZRQ%3D%3D)
R2, R4 | 2 | Resistor 1k, 1/4W | [1/4W 1,0K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4_w_5_1_0_kilo-ohms-1315) | [CFR-25JB-52-1K](https://www.mouser.com/c/?q=CFR-25JB-52-1K)
R3 | 1 | Resistor 10k, 1/4W | [1/4W 10K](https://www.reichelt.com/de/en/shop/product/carbon_film_resistor_1_4w_5_10_kilo-ohms-1338) | [CFR-25JB-52-10K](https://www.mouser.com/en/ProductDetail/YAGEO/CFR-25JB-52-10K?qs=oypCK0zG32646UD7yHncYg%3D%3D)
# Connectors and cables
J1, J3, J4 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut off 3 pieces with 2 pins, the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
J2 | 1 | Pin header 2x4, straight, 2.54 mm pitch (Reichelt: 2x10, cut it to 2x4) | [SL 2X10G 2,54](https://www.reichelt.com/de/en/2-x-10-pin-header-straight-pitch-2-54-sl-2x10g-2-54-p19488.html) | [61300821121](https://www.mouser.com/c/?q=61300821121)
Cables | 1 | Ribbon cable, 16 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split for smaller connectors | [AWG 28-16G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_16-pin_grey_3-m_ring-47640) | 10 x [3365/16FT](https://www.mouser.com/c/?q=517-3365%2F16FT)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_sid_v3_1.jpg" width="280" height="368" alt="Start with soldering the 3 bridges which save you from creating a 2-layer board."> | Start with soldering the 3 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)
<img src="mbhp/mbhp_sid_v3_2.jpg" width="280" height="270" alt="Mount all the parts with the exception of the three ICs."> | Mount all the parts with the exception of the three ICs. Apply power to the module and check the voltage level between pin IC1:Vdd(28) and IC1:Vss(14) - it must be 12V for the 6581 SID, 9V for the 8580 SID.
<img src="mbhp/mbhp_sid_v3_3.jpg" width="280" height="313" alt="Now connect port J2 of the SID module with port J10 of the core module like described in mbhp_sid_c64_psu.pdf and..."> | Now connect port J2 of the SID module with port J10 of the core module like described in <a href="mbhp/mbhp_sid_c64_psu.pdf">mbhp_sid_c64_psu.pdf</a> and <a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">mbhp_4xsid_c64_psu_optimized.pdf</a><br>Ensure the following voltage levels:<br> IC1:Vcc(25) - IC1:Vss(14) = 5V<br> IC2:Vdd(16) - IC2:Vss(8) = 5V<br> IC3:Vdd(16) - IC3:Vss(8) = 5V<br> <br>Program <a href="mios.html">MIOS</a> and the <a href="midibox_sid.html">MIDIbox SID firmware</a> into the PIC like described <a href="mios_bootstrap.html">here</a>, stuff the 3 ICs, connect the Audio Out (J3) with your amplifier or mixer and connect your MIDI keyboard, MIDIbox or your computer with the core module.<br>Feel prepared for a long-night/day/week/month jam session with your new friend, the SID! :-)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Testing </h2></dt>
  <dd>
    <p class="DESC">Most of the details are described in the <a href="midibox_sid_walkthrough.html">MIDIbox SID Walkthrough</a>. Here a summary in short words: once you've uploaded the <a href="midibox_sid.html">MIDIbox SID</a> application, you can play some notes over MIDI channel #1.<br>If you don't hear a sound, upload the sid_testtone application in order to ensure that the core can access the SID module. If you still don't hear a sound, try the mbsid_interconnection_test in order to check if all interconnections between CORE and SID module are working.<br>These three programs can be downloaded from the <a href="mios_download.html">MIOS Download</a> page.</p>
  </dd>
</dl>

<dl>
   <dt><h2>  Premade PCB </h2></dt>
   <dd>
   <p class="INFO">Thanks to Tim aka. SmashTV for creating the PCB layout. Premade MBHP_SID PCBs are available at <a href="https://modularaddict.com/sid-module-pcb-midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.
  </p></dd>
</dl>

<!-- FOOTER -->
