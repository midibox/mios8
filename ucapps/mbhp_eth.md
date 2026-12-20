<!-- HEADER 3 MBHP_ETH Module -->

# MIDIbox Hardware Platform, ETH(ernet) Module

**This module is only supported by [MBHP_CORE_STM32](mbhp_core_stm32.html) and [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html)!**

**For [MBHP_CORE_LPC17](mbhp_core_lpc17.html) just use the integrated Ethernet Interface.**
<div><img src="mbhp/mbhp_eth_proto.jpg" width="550"></div>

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
      <td class="TABCOLOR2"><i>MBHP_ETH</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_eth_v2.pdf">mbhp_eth_v2.pdf</a></td>
      <td class="TABCOLOR2">not available yet</td>
      <td class="TABCOLOR2">-</td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_eth_orderlist.txt">mbhp_eth_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
  </table></dd>
  </dd>
<dl>
   <dt><h2>  IMPORTANT FOR STM32F1 </h2></dt>
   <dd><p class="CL">The resistor array R30 of the <a href="mbhp_core_stm32.html">MBHP_CORE_STM32</a> module shouldn't be connected when the ENC28J60 chip (or SD Card) is used, because pads are configured in Push-Pull mode at 3.3V.<br>
       Ethernet transfers could work unstable with these Pull-Up resistors!</p>
   </dd>
   <dt><h2>  IMPORTANT FOR LPC17 </h2></dt>
   <dd><p class="CL">This module isn't relevant, as <a href="mbhp_core_lpc17.html">MBHP_CORE_LPC17</a> provides an integrated ethernet interface!
   </p></dd>
   <dt><h2>  IMPORTANT FOR STM32F4 </h2></dt>
   <dd><p class="CL">Nothing special for this board, just connect the MBHP_ETH module directly to J16 of the MBHP_CORE_STM32F4 module.
   </p></dd>
</dl>
</dl>

<!-- FOOTER -->
