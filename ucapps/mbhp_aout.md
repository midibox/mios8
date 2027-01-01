<!-- HEADER 3 MBHP AOUT Module -->

# MIDIbox Hardware Platform, AOUT Module

<div><img class="full" src="mbhp/mbhp_aout_main.jpg" width="600" height="390"></div>

The AOUT module provides 8 control voltage (CV) outputs with 12 bit resolution and 2 gate outputs. It is used by various MIDIbox projects to control analog synthesizers and/or FX gear.
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_AOUT_V1</i> | <a href="mbhp/mbhp_aout.pdf">mbhp_aout.pdf</a> | <a href="mbhp/mbhp_aout_v1.brd">mbhp_aout_v1.brd</a> | <a href="mbhp/mbhp_aout_v1.gif">mbhp_aout_v1.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<a href="https://www.midibox.org/dokuwiki/doku.php?id=bipolar_12v_psu">bipolar_12v_psu</a> | Wiki | Wiki article about bipolar PSUs (required to get a +/- 12V voltage)
<a href="mbhp/mbhp_aout_balanced_cv.pdf">mbhp_aout_balanced_cv.pdf</a> | 2k | Balanced output extension, e.g. for a CV range of -5V/+5V
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Pinning </h2></dt>
   <dd>
   <dd>
<p class="INFO">Following projects support the MBHP_AOUT module - in general the MAX525 has to be connected to J10 of the core module, some applications require a different pinning if J10 is shared with other modules:<br>
   </p><dl>
     <dd>
<!-- TABLE files bold=0 -->
! Schematic | AOUT:J1:CS | AOUT:J1:SI | AOUT:J1:SC
<a href="midibox_cv/mbcv_aout_interconnections.pdf">AOUT Example</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox_cv/mbcv_aout_interconnections.pdf">MIDIbox CV</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox_sid/mbsid_aout_interconnections.pdf">MIDIbox SID</a> | <strong>CORE:J6:SI (RC3)</strong> | <strong>CORE:J6:SC (RC1)</strong> | <strong>CORE:J6:RC (RC0)</strong>
<a href="midibox_fm/mbfm_aout_interconnections.pdf">MIDIbox FM</a> | <strong>CORE:J6:SI (RC3)</strong> | <strong>CORE:J6:SC (RC1)</strong> | <strong>CORE:J6:RC (RC0)</strong>
<a href="midibox_seq/mbseq_aout_interconnections.pdf">MIDIbox SEQ</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J14 (RD4)</strong> | <strong>CORE:J10:MD (RD5)</strong>
<a href="midibox/mb64_aout_interconnections.pdf">MIDIbox64 (*)</a> | <strong>CORE:J10:SO (RC5)</strong> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J8:SO (RD0)</strong>
<a href="midibox16e.html">MIDIbox64E</a> | planned |  | 
<!-- /TABLE -->
<p class="INFO">(*) MIDIbox64 supports also the <a href="mbhp_shx8.html">MBHP_SHX8</a> extension for up to 64 CV outputs.</p></dd>
   </dl>
  </dd>
</dd></dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one MBHP_AOUT module with 8 channels. The +/-12V power supply is not listed. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
<p class="DESC">The MAX525 is very expensive. Please check if the <a href="mbhp_aout_lc.html">MBHP_AOUT_LC</a> or <a href="https://www.midibox.org/dokuwiki/aout_ng" target="_blank">MBHP_AOUT_NG</a> module is a better solution for your project.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# Components
IC1, IC2 | 2 | MAX525 12bit DAC, DIP-20 package (MAX525BCPP+ or MAX525ACPP+). The second one is only required for 8 channels | - | [MAX525BCPP+](https://www.mouser.com/c/?q=MAX525BCPP%2B)
for IC1, IC2 | 2 | IC socket, 20 pins (DIP-20) | [GS 20](https://www.reichelt.com/de/en/ic-socket-20-pin-double-spring-contact-gs-20-p8212.html) | [1-2199298-6](https://www.mouser.com/c/?q=1-2199298-6)
D1 | 1 | MAX6007B voltage reference 2.048V, SOT-23 package (MAX6007BEUR+T) | - | [MAX6007BEUR+T](https://www.mouser.com/c/?q=MAX6007BEUR%2BT)
IC3, IC4 | 2 | TL074 operational amplifier, DIP-14 package (e.g. Texas Instruments TL074CN). The second one is only required for 8 channels | [TL 074 DIL](https://www.reichelt.com/de/en/shop/product/operational_amplifier_dil-14-21557) | [TL074CN](https://www.mouser.com/en/ProductDetail/Texas-Instruments/TL074CN?qs=AMJt07B76uv7dLYnj7iLiQ%3D%3D)
for IC3, IC4 | 2 | IC socket, 14 pins (DIP-14) | [GS 14](https://www.reichelt.com/de/en/ic-socket-14-pin-double-spring-contact-gs-14-p8206.html) | [1-2199298-3](https://www.mouser.com/c/?q=1-2199298-3)
T1, T2 | 2 | BC547 transistor, TO-92. Alternatively 2N3904, but note that the outer pins (E and C) are exchanged, so that it has to be mounted the other way round | [BC 547C](https://www.reichelt.com/de/en/npn-to-92-transistor-45-v-0-1-a-0-5-w-bc-547c-p5007.html) | [BC547CTA](https://www.mouser.com/c/?q=BC547CTA)
LED_P | 1 | LED 3 mm, green | [LED 3MM GN](https://www.reichelt.com/de/en/shop/product/led_3_mm_wired_green_74_mcd_38_-10227) | [WP710A10LGD](https://www.mouser.com/c/?q=WP710A10LGD)
LED (gates) | 2 | LED 3 mm, red | [LED 3MM ST RT](https://www.reichelt.com/de/en/led-3-mm-standard-red-led-3mm-st-rt-p6828.html) | [WP710A10LID](https://www.mouser.com/c/?q=WP710A10LID)
R_P1-R_P8 | 8 | Precision trimpot 500 Ohm, 25 turns, adjustment at the top, middle pin with 2.54 mm offset (Bourns 3296<b>Y</b>, the "W" type with pins in one line doesn't fit into the board) | [64Y-500](https://www.reichelt.de/de/de/praezisionspotentiometer-25-gaenge-stehend-500-ohm-64y-500-p2725.html) | [3296Y-1-501LF](https://www.mouser.com/c/?q=3296Y-1-501LF)
R_X1-R_X8 | 8 | Metal film resistor 10k, 1% | [METALL 10,0K](https://www.reichelt.com/de/en/metal-film-resistor-10-0-kohm-metall-10-0k-p11449.html) | [MFR-25FBF52-10K](https://www.mouser.com/c/?q=MFR-25FBF52-10K)
R_Y1-R_Y8, R1 | 9 | Metal film resistor 2.2k, 1% | [METALL 2,20K](https://www.reichelt.com/de/en/shop/product/metal_film_resistor_2_20_kohm-11584) | [MFR-25FBF52-2K2](https://www.mouser.com/c/?q=MFR-25FBF52-2K2)
R4, R6 | 2 | Metal film resistor 1k, 1% | [METALL 1,00K](https://www.reichelt.com/de/en/shop/product/metal_film_resistor_1_00_kohm-11403) | [MFR-25FBF52-1K](https://www.mouser.com/c/?q=MFR-25FBF52-1K)
R3, R5, R7 | 3 | Metal film resistor 470 Ohm, 1% | [METALL 470](https://www.reichelt.com/de/en/metal-film-resistor-470-ohm-metall-470-p11826.html) | [MFR-25FBF52-470R](https://www.mouser.com/c/?q=MFR-25FBF52-470R)
C1 | 1 | Ceramic capacitor 10 nF, 2.5 mm pitch | [X7R-2,5 10N](https://www.reichelt.com/multi-layer-ceramic-capacitor-10n-10-x7r-2-5-10n-p22854.html) | [K103K15X7RF5TL2](https://www.mouser.com/c/?q=K103K15X7RF5TL2)
C2, C4 | 2 | Ceramic capacitor 100 nF, 5 mm pitch (parts with 2.5 mm pitch can be used as well, bend the wires) | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
C3, C5 | 2 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
# Connectors and cables
J1, J2, GROUND, V*, G* | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut it into 2 pieces with 5 pins (J1, J2), 1 piece with 3 pins (GROUND) and 14 single pins (V1-V8, V+1, V+2, V-1, V-2, G1, G2), the remaining pins are spares | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
B1, B2 | 2 | Pin header 2x4, straight, 2.54 mm pitch (Reichelt: 2x10, only 1 piece required, cut it into 2 pieces) | 1 x [SL 2X10G 2,54](https://www.reichelt.com/de/en/2-x-10-pin-header-straight-pitch-2-54-sl-2x10g-2-54-p19488.html) | [61300821121](https://www.mouser.com/c/?q=61300821121)
for B1, B2 | 8 | Jumper, 2.54 mm pitch | [JUMPER 2,54GL RT](https://www.reichelt.com/de/en/shop/product/jumper_red_with_lug-9018) | [M7567-05](https://www.mouser.com/c/?q=M7567-05)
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
<img src="mbhp/mbhp_aout_1.jpg" width="280" height="213" alt="Start with soldering the 3 bridges which save you from creating a 2-layer board."> | Start with soldering the 3 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)
<img src="mbhp/mbhp_aout_2.jpg" width="280" height="210" alt="Mount the MAX6007B shunt at the backside of the PCB."> | Mount the MAX6007B shunt at the backside of the PCB. The side with the single leg goes to the single copper square on your PCB. The two legs on the other side of the 6007 connect to the copper trace and the ground plane. Make sure that you heat up the ground plane with a little bit of solder before you put the 6007 in place. The ground plane will absorb an awful lot of heat, and if your 6007 is already there when you are trying to heat it up it will be fried.
<img src="mbhp/mbhp_aout_3.jpg" width="280" height="219" alt="Mount all the parts except for the ICs and check the power supply voltages (see schematic)."> | Mount all the parts except for the ICs and check the power supply voltages (see <a href="mbhp/mbhp_aout.pdf">schematic</a>).<br>Thereafter put the ICs into the socket and measure the voltages again.<br>Connect the PCB to your MIDIbox - the pinning depends on the application, see above. It's a good idea to start with the <a href="midibox_cv_v1.html">MIDIbox CV</a> application in order to test the module before using another application, since the calibration is easier.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Setup and Calibration </h2></dt>
   <dd>
<p class="DESC">Each channel provides a separate gain trimmer which allow you to adjust the output voltage range.</p>
<p class="DESC"><a href="midibox_cv_v1.html">MIDIbox CV V1</a> users: just follow the instructions at the MIDIbox CV V1 page.</p>
<p class="DESC"><a href="midibox_cv_v2.html">MIDIbox CV V2</a> users: just follow the instructions at the MIDIbox CV V2 page.</p>
<p class="DESC"><a href="midibox_sid.html">MIDIbox SID V1</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 1. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. Now you can control channel #1 with the filter knob, and channel #2 with the resonance knob. Channel #3..#5 output the Pulsewidth modulation path, channel #6..8 the pitch modulation path. If you haven't built the control surface, then just send CC#46 (CutOff) and CC#47 (Resonance) to the MIDIbox.<br>The fun begins once the filter output voltage is modulated by the envelopes and LFOs! :-)</p>
<p class="DESC"><a href="midibox_fm.html">MIDIbox FM</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 1. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. AOUT channel #1/#2 is assigned to Instrument #1, Channel #3/#4 to Instrument #2, Channel #5/#6 to Instrument #3, Channel #7/#8 to Instrument #4. LFO/Envelope Assignments and the Offset can be configured in the AOUT menu of the Control Surface.</p>
<p class="DESC"><a href="midibox_sid.html">MIDIbox SID V2</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 1. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. You can control channel #1 with the filter knob, and channel #2 with the resonance knob with F2A option enabled (-> Ensemble Menu). CutOff and Resonance of the right channel SID are available at Channel #3 and #4. With V2A, volume can be handled a similar way (a second MAX525 required for this case). With F2A and V2A option disabled, up to 8 channels (-> 2 x MAX525) can be controlled from the modulation matrix and within the EXT page. All these possibilities are documented in the <a href="midibox_sid_manual.html">MIDIbox SID Users Manual</a>.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Alternative solutions for CV outputs</h2></dt>
  <dd>
    <ul class="CL">
      <li><a href="mbhp_aout_lc.html">MBHP_AOUT_LC module</a></li>
      <li><a href="https://www.midibox.org/dokuwiki/aout_ng">MBHP_AOUT_NG module</a></li>
    </ul>
  </dd>
</dl>

<!-- FOOTER -->
