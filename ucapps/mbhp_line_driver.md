<!-- HEADER 3 MBHP_LINE_DRIVER Module -->

# MIDIbox Hardware Platform, LINE_DRIVER Module

<div><img src="mbhp/mbhp_line_driver_transmitter_v1.png" width="250" height="210">
           <img src="mbhp/mbhp_line_driver_receiver_v1.png" width="250" height="210"></div>

<div><img src="mbhp/mbhp_line_driver_aout_ng.jpg" width="550" height="348"></div>

The line driver modules have been designed to connect SPI devices and serial shift registers (DINs/DOUTs) to a MIDIbox over long distances. For this purpose two MC3487 are used as transmitter, and two MC3486 as receiver ICs to transfer the serial signals with bidirectional voltages according to ANSI TIA/EIA-422-B (also known as RS-422). With the given hardware connections up to 5m are possible at 1 MBit/s. Even longer cables could work, but haven't been tested at my side. They might require special twisted pair cables at the right impedance (100 Ohm) - however, the given solution works properly with cheap 25pin male-to-male "parallel cables" as known from the PC world which are also used to connect printers (before the USB era).

Two SPI ports are provided. A SPI port can be used to
- extend serial shift register chains (SRIO) such as [MBHP_DIN](mbhp_din.html), [MBHP_DOUT](mbhp_dout.html) and [MBHP_DIO_MATRIX](mbhp_dio_matrix.html)
- connect SPI devices such as [MBHP_AOUT](mbhp_aout.html), [MBHP_AOUT_NG](https://www.midibox.org/dokuwiki/aout_ng), [MBHP_AINSER64](mbhp_ainser64.html), [MBHP_AINSER8](mbhp_ainser8.html)

The first SPI port (J2) is usually connected to the end of the SRIO chain (DIN/DOUT modules) or directly to J8/9 of the core module at the MIDIbox side, and allows to connect additional DIN/DOUT modules at the receiver side.

The second SPI port (J19) is usually connected to J19 of the core module, and to SPI devices at the receiver side.

Note that both SPI ports can handle two devices: a separate DIN and DOUT chain can be connected to J2, and two SPI devices can be connected to J19, because two chip select lines (RC1 and RC2) are available.
<dl>
  <dt><h2>  Typical Use Cases </h2></dt>
  <p class="DESC">Here some wiring examples for typical use cases:</p>
  <p></p><div><img src="mbhp/mbhp_line_driver_usecase_direct.png" width="550" height="523"></div>
  <ul class="CL">
    <li>J8/9 (the SRIO port) of the core module is directly connected to J2 of the transmitter module
    </li><li>The J2_SI jumper is mounted, so that the J2:SI pin is directly routed to the transmitter port
    </li><li>J19 of the core module is directly connected to J19 of the transmitter module
    </li><li>JCI port not used here (they would allow to route two additional input signals through the cable
    </li><li>a long cable between transmitter and receiver module
    </li><li>DIN/DOUT modules connected to J2 at the receiver module
    </li><li>one or two SPI devices connected to J19 of the receiver module
  </li></ul>
  <p class="DESC">Following diagram shows how DIN/DOUT connections could be extended:</p>
  <p></p><div><img src="mbhp/mbhp_line_driver_usecase_srio_ext1.png" width="550" height="749"></div>
  <ul class="CL">
    <li>One or more DINX4/DOUTX4 modules are connected to J8/9 of the core module with a <a href="mbhp/mbhp_dindout_r5_chain.jpg">Y cable</a>
    </li><li>J2 of the MBHP_DOUTX4 module connected to J2 of the transmitter module
    </li><li>The J2_SI jumper is <b>not</b> mounted! Instead the J2:SI pin of the DINX4 module is connected with a cable to the J2:SI input of the transmitter module
    </li><li>J19 of the core module is directly connected to J19 of the transmitter module
    </li><li>JCI port not used here
    </li><li>a long cable between transmitter and receiver module
    </li><li>Additional DINX4/DOUTX4 modules connected to J2 of the receiver module, again with a Y cable
    </li><li>one or two SPI devices connected to J19 of the receiver module
  </li></ul>
  <p class="DESC"><a href="midibox_seq.html">MIDIbox SEQ</a> users will prefer this wiring:</p>
  <p></p><div><img src="mbhp/mbhp_line_driver_usecase_mbseq.png" width="550" height="590"></div>
  <ul class="CL">
    <li>J8/9 (the SRIO port) of the core module connected to J1 of the MBSEQ Frontpanel PCB
    </li><li>J2 of the Frontpanel PCB connected to J2 of the transmitter module
    </li><li>The J2_SI jumper is mounted, so that the J2:SI pin is directly routed to the transmitter port
    </li><li>J19 of the core module is directly connected to J19 of the transmitter module
    </li><li>JCI port not used here (it's planned to use these lines for DIN Sync Clock and Start/Stop input in future)
    </li><li>a long cable between transmitter and receiver module
    </li><li>DOUTX4 module connected to J2 at the receiver module<br>
        This module can output 8 Gates, 8 Clocks (incl. Start/Stop) and 16 additional Gates/Drum Triggers<br>
        Note that a second DOUTX4 module could be connected behind this one for +32 additional gates/drum triggers
        (MBSEQ firmware supports up to 48 gates/drum triggers aside from the "common" gates which correlate to the CV outputs)
    </li><li>a AOUT_NG module connected to the JAOUT port of the receiver module (it has a matching 5-pin layout which is used by AOUT modules)
  </li></ul>
</dl>

<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><p class="DESC">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</p>

<!-- TABLE files bold=0 -->
! Module | Schematic | Layout Data | Quick-view
<i>Transmitter</i> | <a href="mbhp/mbhp_line_driver_transmitter.pdf">mbhp_line_driver_transmitter.pdf</a> | <a href="mbhp/mbhp_line_driver_transmitter_v1.brd">...transmitter_v1.brd</a> | <a href="mbhp/mbhp_line_driver_transmitter_v1.png">...transmitter_v1.png</a>
<i>Receiver</i> | <a href="mbhp/mbhp_line_driver_receiver.pdf">mbhp_line_driver_receiver.pdf</a> | <a href="mbhp/mbhp_line_driver_receiver_v1.brd">...receiver_v1.brd</a> | <a href="mbhp/mbhp_line_driver_receiver_v1.png">...receiver_v1.png</a>
<!-- /TABLE -->
</dd>
  <dd>
<!-- TABLE files bold=0 -->
# Additional informations
! File | Size | Description
<a href="#parts">Parts List</a> | - | What you have to buy for both modules (see below)
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2 id="parts">  Parts List </h2></dt>
   <dd>
<p class="DESC">Parts for one transmitter and one receiver module. The description contains everything you need to find a part at any distributor (e.g. DigiKey, TME), the last columns link to matching parts at <a href="https://www.reichelt.de/" target="_blank">Reichelt</a> and <a href="https://www.mouser.com/" target="_blank">Mouser</a>. If a distributor sells a part in a different size, the number of pieces is noted in front of the link.</p>
  <dd>
<!-- TABLE bom -->
! Part Name | Qty | Description | Reichelt | Mouser
# Transmitter
IC1, IC2 | 2 | MC3487, DIP-16 package (e.g. Texas Instruments MC3487N) | [MC 3487 DIL](https://www.reichelt.com/quad-transmitter-rs-422-rs-423-dip-16-mc-3487-dil-p11346.html) | [MC3487N](https://www.mouser.com/ProductDetail/Texas-Instruments/MC3487N?qs=X1HXWTtiZ0Q%2BdD8h9OL98w%3D%3D)
for IC1, IC2 | 2 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C1, C2 | 2 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
R1, R2 | 2 | Resistor 100 Ohm, 1/4W, mounted upright | [1/4W 100](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-100-ohms-1-4w-100-p1336.html) | [CFR-25JB-52-100R](https://www.mouser.com/ProductDetail/YAGEO/CFR-25JB-52-100R?qs=oypCK0zG326FyEspvm4iyg%3D%3D)
J2, J19 | 2 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J25 | 1 | D-Sub socket, female, 25 pins, right angle, PCB mounting, US footprint | [D-SUB BU 25US](https://www.reichelt.com/d-sub-socket-25-pin-angled-rm-7-2-d-sub-bu-25us-p6971.html) | [L77SDB25SA4CH4F](https://www.mouser.com/en/ProductDetail/Amphenol-Commercial-Products/L77SDB25SA4CH4F?qs=mq7kV%2Fq8lk7Keap7E4tqQg%3D%3D)
for J2_SI | 1 | Jumper, 2.54 mm pitch | [JUMPER 2,54GL RT](https://www.reichelt.com/de/en/shop/product/jumper_red_with_lug-9018) | [M7567-05](https://www.mouser.com/c/?q=M7567-05)
# Receiver
IC1, IC2 | 2 | MC3486, DIP-16 package (e.g. Texas Instruments MC3486N) | [MC 3486 DIL](https://www.reichelt.com/de/en/quad-receiver-rs-422-rs-423-dip-16-mc-3486-dil-p11345.html) | [MC3486N](https://www.mouser.com/ProductDetail/Texas-Instruments/MC3486N?qs=X1HXWTtiZ0SOXV%2Bs1o9gXw%3D%3D)
for IC1, IC2 | 2 | IC socket, 16 pins (DIP-16) | [GS 16](https://www.reichelt.com/de/en/shop/product/ic_socket_16-pin_double_spring_contact-8208) | [1-2199298-4](https://www.mouser.com/en/ProductDetail/TE-Connectivity/1-2199298-4?qs=fK8dlpkaUMvpL10rY9Abiw%3D%3D)
C1, C2 | 2 | Ceramic capacitor 100 nF, 2.5 mm pitch | [Z5U-2,5 100N](https://www.reichelt.com/de/en/multilayer-capacitor-100-nf-50-100-v-z5u-20-rm-2-5-z5u-2-5-100n-p22977.html) | [C320C104K5R5TA7301](https://www.mouser.com/en/ProductDetail/KEMET/C320C104K5R5TA7301?qs=cWONFOU2MXytiO%2Fz22pl%2Bg%3D%3D)
R1-R10 | 10 | Resistor 100 Ohm, 1/4W, mounted upright | [1/4W 100](https://www.reichelt.com/de/en/carbon-film-resistor-1-4-w-5-100-ohms-1-4w-100-p1336.html) | [CFR-25JB-52-100R](https://www.mouser.com/ProductDetail/YAGEO/CFR-25JB-52-100R?qs=oypCK0zG326FyEspvm4iyg%3D%3D)
J8/9, J19 | 2 | Box header 2x5, straight, 2.54 mm pitch (German: "Wannenstecker") | [WSL 10G](https://www.reichelt.com/de/en/shop/product/box_connector_10-pin_straight-22816) | [61201021621](https://www.mouser.com/c/?q=61201021621)
J25 | 1 | D-Sub socket, female, 25 pins, right angle, PCB mounting, US footprint | [D-SUB BU 25US](https://www.reichelt.com/d-sub-socket-25-pin-angled-rm-7-2-d-sub-bu-25us-p6971.html) | [L77SDB25SA4CH4F](https://www.mouser.com/en/ProductDetail/Amphenol-Commercial-Products/L77SDB25SA4CH4F?qs=mq7kV%2Fq8lk7Keap7E4tqQg%3D%3D)
# For both modules
J2_SI, JCI, JAOUT | 1 | Pin header 1x36, straight, 2.54 mm pitch. Cut off 1 piece with 2 pins (J2_SI) and 1 piece with 3 pins (JCI) for the transmitter, 1 piece with 3 pins (JCI) and 1 piece with 5 pins (JAOUT) for the receiver | [SL 1X36G 2,54](https://www.reichelt.com/de/en/shop/product/36-pin_header_straight_pitch_2_54-19504) | [68000-136HLF](https://www.mouser.com/c/?q=68000-136HLF)
Cables | 4 | IDC socket 2x5, 2.54 mm pitch (German: "Pfostenbuchse") | [PFL 10](https://www.reichelt.com/de/en/shop/product/10-pin_idc_socket_with_strain_relief-14571) | [61201023021](https://www.mouser.com/c/?q=61201023021)
Cables | 1 | Ribbon cable, 10 wires, 1.27 mm pitch, 3 m (Mouser sells it per foot) | [AWG 28-10G 3M](https://www.reichelt.com/de/en/shop/product/flat_ribbon_cable_awg_28_10-pin_grey_3-m_ring-47637) | 10 x [3365/10FT](https://www.mouser.com/en/ProductDetail/3M-Electronic-Solutions-Division/3365-10-CUT-LENGTH?qs=IOh0O5QtZ92VWnFEwLTckA%3D%3D)
Long cable | 1 | D-Sub cable, 25 pins, male to male, all pins connected 1:1 ("parallel cable"), 3 m. Other lengths are possible, up to 5 m have been tested. Outside of Germany it's best to search for a "DB25 male to male straight through cable" at a PC accessories shop, the cables at Mouser are very expensive | [AK 4013](https://www.reichelt.com/de/en/shop/product/d-sub_cable_1_1_25-pin_st_st_3m-30050) | -
<!-- /TABLE -->
</dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Forum Thread</h2></dt>
   <p class="INFO">The line driver modules are discussed in <a href="https://forum.midibox.org/t/revised-25-pin-breakout-port/18658" target="_blank">this forum thread</a>.</p>
</dl>

<dl>
   <dt><h2>  Premade PCB </h2></dt>
   <p class="INFO">Premade PCBs are available at Modular Addict: <a href="https://modularaddict.com/line-driver-transmitter-pcb-midibox" target="_blank">Line Driver Transmitter PCB</a> and <a href="https://modularaddict.com/line-driver-receiver-pcb-midibox" target="_blank">Line Driver Receiver PCB</a>.</p>
   <p class="INFO">Alternatively the .brd files could be produced at <a href="https://oshpark.com" target="_blank">OSH Park</a>. Ca. US $24 for 3 PCBs, makes ca. US $50 for 3 transmitter and 3 receiver PCBs. Only 1 transmitter and 1 receiver PCB is required, so that it makes sense to combine orders (come together in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>).
</p></dl>

<!-- FOOTER -->
