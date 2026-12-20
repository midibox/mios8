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
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>Transmitter</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_line_driver_transmitter.pdf">mbhp_line_driver_transmitter.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_line_driver_transmitter_v1.brd">...transmitter_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_line_driver_transmitter_v1.png">...transmitter_v1.png</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>Receiver</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_line_driver_receiver.pdf">mbhp_line_driver_receiver.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_line_driver_receiver_v1.brd">...receiver_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_line_driver_receiver_v1.png">...receiver_v1.png</a></td>
    </tr>
  </table></dd>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Additional informations</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_line_driver_orderlist.txt">mbhp_line_driver_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist for both modules</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Forum Thread</h2></dt>
   <p class="INFO">The line driver modules are discussed in <a href="https://forum.midibox.org/t/revised-25-pin-breakout-port/18658" target="_blank">this forum thread</a>.</p>
</dl>

<dl>
   <dt><h2>  Premade PCB </h2></dt>
   <p class="INFO">Premade PCBs are currently not available in SmashTV's shop, but the .brd files could be produced at <a href="https://oshpark.com" target="_blank">OSH Park</a>. Ca. US $24 for 3 PCBs, makes ca. US $50 for 3 transmitter and 3 receiver PCBs. Only 1 transmitter and 1 receiver PCB is required, so that it makes sense to combine orders (come together in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum</a>).
</p></dl>

<!-- FOOTER -->
