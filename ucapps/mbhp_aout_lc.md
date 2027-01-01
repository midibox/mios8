<!-- HEADER 3 MBHP AOUT LC Module -->

# MIDIbox Hardware Platform, AOUT LC Module

<div><img class="full" src="mbhp/mbhp_aout_lc.jpg" width="378" height="251"></div>

The idea behind the MBHP_AOUT_LC module was to realize control outputs with parts that are easy to get in most countries. I started with this project after a discussion with Karl Dalen about the difficulity to find DIY friendly DACs with a serial interface. He proposed [these circuits](https://www.midibox.org/users/kd/KDdac.pdf), and I selected the discrete solution because of the simplicity. Some people requested to bring a ready made PCB into the MIDIbox Hardware Platform, so here it is!

In difference to the [MBHP_AOUT](mbhp_aout.html) or <a href="">MBHP_AOUT_NG</a> module, this project doesn't require a special (expensive and hard to get) DAC IC, instead resistors are formed to a discrete R-2R ladder network. Building such a circuit means a lot of soldering effort, but as the MBHP is indented as a Do-It-Yourself platform, and not as a commercial product, this argument is very weak. However, the resistor ladder could be replaced by a DAC with parallel interface (see Karl's [schematics](https://www.midibox.org/users/kd/KDdac.pdf)), this would still have the advantage, that the DACs are accessible via a serial chain (-> low number of uC pins are allocated), and that the software driver doesn't need to be adapted for a proprietary interface.

Regarding the quality of the "discrete DAC" outputs it should be mentioned, that it directly depends on the chosen resistors. The tolerance should be 1% or lower (Metalfilm) and stable over the typical temperature range. The results can be dramatically improved by selecting the best matching resistors: just buy a set of 100 pieces (see the [parts list](#parts)), measure the resistance and take the ones with the best matching values for the ladder circuit.

Another typical problem of cheap DACs (not only of this circuit, but also for cheap integrated DACs) is, that there is some "zipper noise" each time a new voltage is selected. The intensity of this noise depends on the bits which are toggled when a new voltage is selected - the leftmost bits (most signifigant bits) will produce the highest zipper noise. Even I can see this noise on my scope, I haven't noticed an audible effect with a discrete Moog- and CEM3378 filter, yet. Also CV controlled Korg MS-20 oscillators are working well with it. However, this is an explicit warning for those who expect perfect results! The zipper noise can be completely eliminated by adding a S&H circuit behind the DAC. By using the [NJU7304](mbhp_shx8.html) this would also increase the number of available channels - on the other hand this solution requires once again a special IC or a lot of additional discrete ciruitry - it's a disaster! :-/

For those who don't feel disappointed yet, here two audio examples which demonstrate which results can be expected when the AOUT_LC module is connected between a MIDIbox SID and a CEM3378 filter: <a href="https://forum.midibox.org/t/cem3378-filter-first-impressions/5204" target="_blank">Forum Posting #1</a>, <a href="https://forum.midibox.org/t/cem3378-schematic/8890" target="_blank">Forum Posting #2</a>.
<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>MBHP_AOUT_LC_V1</i> | <a href="mbhp/mbhp_aout_lc.pdf">mbhp_aout_lc.pdf</a> | <a href="mbhp/mbhp_aout_lc_v1.brd">mbhp_aout_lc_v1.brd</a> | <a href="mbhp/mbhp_aout_lc_v1.gif">mbhp_aout_lc_v1.gif</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for this module (see below)
<a href="https://www.midibox.org/dokuwiki/doku.php?id=bipolar_12v_psu">bipolar_12v_psu</a> | Wiki | Wiki article about bipolar PSUs (required to get a +/- 12V voltage)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Resolution </h2></dt>
   <dd>
<p class="DESC">In order to increase the flexibility, the MBHP_AOUT_LC PCB provides two different resolution options. The first channel can either be controlled with 12bit or 8bit resolution, the second channel with 4bit or 8bit resolution:</p>
<p></p><div><img src="mbhp/mbhp_aout_lc_res_options.gif" width="548" height="100"></div>
<p class="DESC">The 12/4 bit option is used by <a href="midibox_sid.html">MIDIbox SID</a> (the filter is controlled with 12bit, the resonance with 4bit only).<br>
In the <a href="midibox_cv_v1.html">MIDIbox CV V1</a> firmware the resolution option is selectable. 8/8bit is enough if the module should control V/Oct CV inputs via Note or CC events. 12/4bit should be selected if channel #1 is connected to a Hz/V input, or if high-resolution events (NRPNs, PitchWheel) are desired.</p>
  </dd>
</dl>

<dl>
   <dt><h2>  Pinning </h2></dt>
   <dd>
   <dd>
<p class="INFO">Following projects support the MBHP_AOUT_LC module - note that the pinning to the Core module is different:<br>
   </p><dl>
     <dd>
<!-- TABLE files bold=0 -->
! Schematic | AOUT_LC:J1:SO | AOUT_LC:J1:SC | AOUT_LC:J1:RC
<a href="midibox_cv/mbcv_aout_lc_interconnections.pdf">MIDIbox CV</a> | <strong>CORE:J10:RC (RC4)</strong> | <strong>CORE:J10:MD (RD5)</strong> | <strong>CORE:J10:SO (RC5)</strong>
MIDIbox FM | <strong>CORE:J6:SC (RC1)</strong> | <strong>CORE:J6:RC (RC0)</strong> | <strong>CORE:J6:SI (RC3)</strong>
<a href="midibox_sid/mbsid_aout_lc_interconnections.pdf">MIDIbox SID (*)</a> | <strong>CORE:J6:SC (RC1)</strong> | <strong>CORE:J6:RC (RC0)</strong> | <strong>CORE:J6:SI (RC3)</strong>
<!-- /TABLE -->
<p class="INFO">(*) MIDIbox SID V1.7303 and higher!</p></dd>
   </dl>
  </dd>
</dd></dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one AOUT_LC module with two channels. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
IC1, IC2 | 2 | 74HC595, DIP-16 package (e.g. Texas Instruments SN74HC595N) | [74HC 595](https://www.reichelt.com/de/en/shop/product/shift_register_3-state_output_2_6_v_dil-16-3269) | [SN74HC595N](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74HC595N?qs=IEl3ej0IqwBTHkYa8XPoMQ%3D%3D)
for IC1, IC2 | 2 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
IC3 | 1 | TL072 operational amplifier, DIP-8 package (e.g. Texas Instruments TL072CP) | [TL 072 DIP](https://www.reichelt.com/de/en/j-fet-operational-amplifier-2-fold-16-v-s-4-mhz-dip-8-tl-072-dip-p21556.html) | [TL072CP](https://www.mouser.com/en/ProductDetail/Texas-Instruments/TL072CP?qs=5nGYs9Do7G3e6Tx9uHIgUA%3D%3D)
for IC3 | 1 | IC socket, 8 pins (DIP-8) | [GS 8](https://www.reichelt.com/de/en/ic-socket-8-pin-double-spring-contact-gs-8-p8230.html) | [1-2199298-2](https://www.mouser.com/c/?q=1-2199298-2)
R1-R49, R51 | 50 | Metal film resistor 10k, 1% or better. It makes sense to buy 100 pieces and to select the best matching resistors for R1-R48, see above | [METALL 10,0K](https://www.reichelt.com/de/en/metal-film-resistor-10-0-kohm-metall-10-0k-p11449.html) | [MFR-25FBF52-10K](https://www.mouser.com/c/?q=MFR-25FBF52-10K)
R50, R52 | 2 | Metal film resistor 47k, 1% | [METALL 47,0K](https://www.reichelt.com/de/en/shop/product/metal_film_resistor_47_0_kohm-11823) | [MFR-25FBF52-47K](https://www.mouser.com/c/?q=MFR-25FBF52-47K)
P1, P3 | 2 | Trimpot 100k, 10 mm, upright (Piher PT10LH) | [PT 10-S 100K](https://www.reichelt.com/setting-potentiometer-vertical-10mm-100-k-ohm-pt-10-s-100k-p14635.html) | [PT10LH01-104A2020](https://www.mouser.com/c/?q=PT10LH01-104A2020)
P2, P4 | 2 | Trimpot 10k, 10 mm, upright (Piher PT10LH) | [PT 10-S 10K](https://www.reichelt.com/de/en/setting-potentiometer-vertical-10mm-10-k-ohm-pt-10-s-10k-p14636.html) | [PT10LH01-103A2020](https://www.mouser.com/c/?q=PT10LH01-103A2020)
C1 | 1 | Electrolytic capacitor 100 uF, 16V, radial, 2.5 mm pitch | [RAD 100/16](https://www.reichelt.com/de/en/electrolytic-capacitor-6-3-x-11-mm-spacing-2-5-mm-rad-100-16-p15101.html) | [ECA-1CM101I](https://www.mouser.com/c/?q=ECA-1CM101I)
C2, C3, C4, C6 | 4 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
C5, C7 | 2 | Electrolytic capacitor 10 uF, 35V or more, radial, 2 or 2.5 mm pitch, 5 mm diameter | [RAD 10/35](https://www.reichelt.com/de/en/shop/product/electrolytic_capacitor_5_x_11_mm_spacing_2_0_mm-23716) | [ECA-1HM100](https://www.mouser.com/c/?q=ECA-1HM100)
J1-J6 | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut off 2 pieces with 5 pins (J1, J2), 2 pieces with 2 pins (J4, J5) and one piece with 9 (J3) and 3 pins (J6) | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
for J3 | 2 | Jumper, 2.54 mm pitch | [JUMPER 2,54GL RT](https://www.reichelt.com/de/en/shop/product/jumper_red_with_lug-9018) | [M7567-05](https://www.mouser.com/c/?q=M7567-05)
Cables | 1 | Ribbon cable, 10 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot). Can be split into smaller cables | [AWG 28-10G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_10-pin_grey_3-m_ring-47637) | 10 x [3365/10FT](https://www.mouser.com/en/ProductDetail/3M-Electronic-Solutions-Division/3365-10-CUT-LENGTH?qs=IOh0O5QtZ92VWnFEwLTckA%3D%3D)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd>
<!-- TABLE steps bold=0 -->
<img src="mbhp/mbhp_aout_lc_1.jpg" width="280" height="182" alt="Start with soldering the 7 bridges which save you from creating a 2-layer board."> | Start with soldering the 7 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)
<img src="mbhp/mbhp_aout_lc_2.jpg" width="280" height="172" alt="Mount all parts except for the ICs and check the power supply voltages (see schematic)"> | Mount all parts except for the ICs and check the power supply voltages (see <a href="mbhp/mbhp_aout_lc.pdf">schematic</a>)
<img src="mbhp/mbhp_aout_lc_3.jpg" width="280" height="185" alt="Add the wire between pin #9 of IC2 and J2 at the bottom."> | Add the wire between pin #9 of IC2 and J2 at the bottom. Note that this wire is only required if the module should be chained with other MBHP_AOUT_LC modules.)
<img src="mbhp/mbhp_aout_lc_4.jpg" width="280" height="192" alt="Mount the jumpers and the additional wire at J3 in order to select the resolution."> | Mount the jumpers and the additional wire at J3 in order to select the resolution.
<img src="mbhp/mbhp_aout_lc_5.jpg" width="280" height="180" alt="Stuff the ICs and check the power again."> | Stuff the ICs and check the power again. Now you can connect the module to your MIDIbox - the pinning depends on the application, see above.
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Setup and Calibration </h2></dt>
   <dd>
<p class="DESC">Each channel provides a separate gain and offset trimmer which allow you to adjust the output voltage range.</p>
<p class="DESC"><a href="midibox_cv_v1.html">MIDIbox CV V1</a> users: just follow the instructions at the MIDIbox CV V1 page.</p>
<p class="DESC"><a href="midibox_cv_v2.html">MIDIbox CV V2</a> users: just follow the instructions at the MIDIbox CV V2 page.</p>
<p class="DESC"><a href="midibox_sid.html">MIDIbox SID V1</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 2. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. Now you can control channel #1 with the filter knob, and channel #2 with the resonance knob. If you haven't built the control surface, then just send CC#46 (CutOff) and CC#47 (Resonance) to the MIDIbox.<br>The fun begins once the filter output voltage is modulated by the envelopes and LFOs! :-)</p>
<p class="DESC"><a href="midibox_fm.html">MIDIbox FM</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 2. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. AOUT channel #1/#2 is assigned to Instrument #1, Channel #3/#4 to Instrument #2, Channel #5/#6 to Instrument #3, Channel #7/#8 to Instrument #4. LFO/Envelope Assignments and the Offset can be configured in the AOUT menu of the Control Surface.</p>
<p class="DESC"><a href="midibox_sid.html">MIDIbox SID V2</a> users: open the "setup_*.asm" file of the application and set the "ENABLE_AOUT" switch to 2. Thereafter <a href="howto_tools_gpasm.html">rebuild</a> the project and upload the new .hex file to the core. You can control channel #1 with the filter knob, and channel #2 with the resonance knob with F2A option enabled (-> Ensemble Menu). With two chained MBHP_AOUT_LC modules, you can control CutOff and Resonance of the right channel SID the same way. With V2A, volume can be handled a similar way (4 chained AOUT_LC modules required for this case). With F2A and V2A option disabled, up to 8 channels can be controlled from the modulation matrix and within the EXT page. All these possibilities are documented in the <a href="midibox_sid_manual.html">MIDIbox SID Users Manual</a>.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Alternative solutions for CV outputs</h2></dt>
  <dd>
    <ul class="CL">
      <li><a href="mbhp_aout.html">MBHP_AOUT_LC module</a></li>
      <li><a href="https://www.midibox.org/dokuwiki/aout_ng">MBHP_AOUT_NG module</a></li>
    </ul>
  </dd>
</dl>

<!-- FOOTER -->
