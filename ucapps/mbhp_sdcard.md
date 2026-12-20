<!-- HEADER 3 MBHP_SDCARD -->

# MIDIbox Hardware Platform, SD Card

**This page is under construction!**

**SD Cards are only officially supported by the [MBHP_CORE_STM32](mbhp_core_stm32.html), [MBHP_CORE_LPC17](mbhp_core_lpc17.html) and [MBHP_CORE_STM32F4 module](mbhp_core_stm32f4.html)! An experimental driver is available for the old PIC based [MBHP_CORE](mbhp_core.html) module as well, but it isn't used by any application. Instead, PIC based applications use [BankStick(s)](mbhp_bankstick.html) as storage device.**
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
      <td class="TABCOLOR2"><i>MBHP_SDCARD</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_sdcard.pdf">mbhp_sdcard.pdf</a></td>
      <td class="TABCOLOR2">not available yet</td>
      <td class="TABCOLOR2">-</td>
    </tr>
  </table></dd>
<dl>
  <dt><h2>  Low-Cost Adapter </h2></dt>
  <dd>
  <dd><p class="INFO">Thanks to Baptistou for this useful tip!<br>
Today Micro SD Cards are mostly sold together with an adapter socket. We can solder the cables directly on this adapter, and we are still able to plug/unplug the Micro SD Card.
    </p><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_1.jpg" width="280" height="159" border="0" alt="For this solution, you will need a short 10 conductor flat ribbon cable (shouldn't be longer than 10 cm), a 10 pin..."></td>
      <td class="TABCOLOR2">For this solution, you will need a short 10 conductor flat ribbon cable (shouldn't be longer than 10 cm), a 10 pin insulation displacement connector (IDC), a Micro SD Card adapter socket and the SD Card itself.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_2.jpg" width="280" height="161" border="0" alt="Prepare the assembly of the IDC by centering the cable between the two halves of the connector."></td>
      <td class="TABCOLOR2">Prepare the assembly of the IDC by centering the cable between the two halves of the connector.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_3.jpg" width="280" height="193" border="0" alt="Use a vise (or optionally a pair of pliers) to squeeze the parts of the IDC connector together."></td>
      <td class="TABCOLOR2">Use a vise (or optionally a pair of pliers) to squeeze the parts of the IDC connector together. This has to be done very carefully, so that the clips of the connector don't break. If you never did this before, buy two or three IDC connectors (they are cheap!) because you will probably need some practice. ;)
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_4.jpg" width="280" height="180" border="0" alt="Finally fold the cable over the connector and mount the strain relief on the top."></td>
      <td class="TABCOLOR2">Finally fold the cable over the connector and mount the strain relief on the top.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_5.jpg" width="280" height="151" border="0" alt="Prepare the other end of the cable."></td>
      <td class="TABCOLOR2">Prepare the other end of the cable. See the picture, which wires are required - unneeded wires can be shortened, this gives you a better orientation.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_6.jpg" width="280" height="150" border="0" alt="Prepare the SD Card adapter by soldering small solder blobs on the pads."></td>
      <td class="TABCOLOR2">Prepare the SD Card adapter by soldering small solder blobs on the pads.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_7.jpg" width="280" height="140" border="0" alt="Now solder the RC1 and SC wire (see also this schematic)."></td>
      <td class="TABCOLOR2">Now solder the RC1 and SC wire (see also <a href="mbhp/mbhp_sdcard.pdf">this schematic</a>).
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_8.jpg" width="280" height="148" border="0" alt="Continue with SI (connected to DO pad) and SO (connected to DI pad)."></td>
      <td class="TABCOLOR2">Continue with SI (connected to DO pad) and SO (connected to DI pad).
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_9.jpg" width="280" height="161" border="0" alt="Continue with Vd (+5V)."></td>
      <td class="TABCOLOR2">Continue with Vd (+5V).
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_10.jpg" width="280" height="149" border="0" alt="Finally solder the two Vs (Ground) wires."></td>
      <td class="TABCOLOR2">Finally solder the two Vs (Ground) wires.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_11.jpg" width="280" height="133" border="0" alt="Now you can plug the Micro SD Card into the adapter."></td>
      <td class="TABCOLOR2">Now you can plug the Micro SD Card into the adapter.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_sdcard_lowcost_12.jpg" width="280" height="187" border="0" alt=""></td>
      <td class="TABCOLOR2">Done!
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>
<dl>
   <dt><h2>  Alternative Low Cost SD Card Adapter </h2></dt>
   <dd><table cellspacing="0" cellpadding="0">
     <tr>
       <td><img src="midibox_seq/mbseqv3_v4_upgrade7.jpg" width="280" height="234" border="0" alt="Picture of a low-cost SD Card adapter made of a floppy edge connector of an old PC."></td>
       <td class="TABCOLOR2">Picture of a low-cost SD Card adapter made of a floppy edge connector of an old PC.<br>Thanks to <a href="https://uanr.com/sdfloppy" target="_blank">Rob Wentworth</a> for this inspiration!</td>
     </tr>
  </table></dd>
</dl>
<dl>
   <dt><h2>  Alternative Adapter for <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module </h2></dt>
   <dd><p class="CL">See this <a href="https://forum.midibox.org/t/sd-card-reader-3m-alternative/19275" target="_blank">forum posting</a>. Many thanks to Tashikoma for the great idea!</p>
<div><img src="mbhp/mbhp_sdcard_lowcost_pcbmount.jpg" width="550" border="0" alt=""></div>
   </dd>
</dl>
<dl>
   <dt><h2>  IMPORTANT for MBHP_CORE_STM32</h2></dt>
   <dd><p class="CL">The resistor array R30 of the <a href="mbhp_core_stm32.html">MBHP_CORE_STM32</a> module shouldn't be connected when a SD Card is used, because pads are configured in Push-Pull mode at 3.3V.<br>
       SD Card transfers could work unstable with these Pull-Up resistors!</p>
   <dt><h2>  IMPORTANT FOR LPC17 </h2></dt>
   <dd><p class="CL">No special treatment, J16 of the <a href="mbhp_core_lpc17.html">MBHP_CORE_LPC17</a> module is assigned for 3.3V devices only.
   </p></dd>
   <dt><h2>  IMPORTANT FOR MBHP_CORE_STM32F4 </h2></dt>
   <dd><p class="CL">The <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module has an on-board SD Card adapter.
   </p></dd>
</dd></dl>
</dd></dl>

<!-- FOOTER -->
