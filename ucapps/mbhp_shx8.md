<!-- HEADER 3 MBHP SHX8 Module -->

# MIDIbox Hardware Platform, SHX8 Module

<div><img src="mbhp/mbhp_shx8.jpg" width="600" height="377"></div>

**This module is [expired](mbhp_expired.html), as the NJU7304 chip isn't produced anymore!**

The MBHP_SHX8 module expands [MBHP_AOUT](mbhp_aout.html) to up to 64 CV outputs. It consists of 8 Sample&Hold chips which multiplex the analog outputs of the MAX525. Please note that this module requires special support from the application which is not possible in all cases. Currently only the [MIDIbox64](midibox64.html) can drive the module, the worst case latency is 8 mS!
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
      <td class="TABCOLOR2"><i>MBHP_SHX8_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8.pdf">mbhp_shx8.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_v1.brd">mbhp_shx8_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_v1.gif">mbhp_shx8_v1.gif</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_orderlist.txt">mbhp_shx8_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.mouser.com/" target="_blank">Mouser</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_shx8_interconnections.pdf">mbhp_shx8_interconnections.pdf</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">connection diagram for the SHX8 module</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Pinning </h2></dt>
   <dd>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
<p class="INFO">Following projects support the MBHP_SHX8 module:<br>
   </p><dl>
     <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
     <tr>
       <td class="TABCOLOR1"><span class="fs-small"><strong>Application</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:SO</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:SC</strong></span></td>
       <td class="TABCOLOR1"><span class="fs-small"><strong>SHX8:J1:RC</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox64.html">MIDIbox64</a></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J10:RC (RC4)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J8:DO (RD0)</strong></span></td>
       <td class="TABCOLOR2"><span class="fs-small"><strong>CORE:J14 (RD4)</strong></span></td>
     </tr>
     <tr>
       <td class="TABCOLOR2"><a href="midibox16e.html">MIDIbox64E</a></td>
       <td class="TABCOLOR2" colspan="3"><span class="fs-small">planned</span></td>
     </tr>
     </table></dd>
   </dl>
  </table></dd>
</dd></dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_shx8_1.jpg" width="280" height="230" border="0" alt="Start with soldering the 48 (!) bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 48 (!) bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_shx8_2.jpg" width="280" height="251" border="0" alt="Mount all parts with exception of the ICs and check the power supply voltages (see schematic."></td>
      <td class="TABCOLOR2">Mount all parts with exception of the ICs and check the power supply voltages (see <a href="mbhp/mbhp_shx8.pdf">schematic</a>. Thereafter put the ICs into the socket and measure the voltages again.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_shx8_3.jpg" width="280" height="198" border="0" alt="Connect the PCB to the AOUT module and to your MIDIbox - the pinning depends on the application, see above."></td>
      <td class="TABCOLOR2">Connect the PCB to the AOUT module and to your MIDIbox - the pinning depends on the application, see above. It's a good idea to start with the <a href="midibox_cv_v1.html">MIDIbox CV V1</a> application in order to test the module before using another application, since the usage is easier.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Note </h2></dt>
  <dd>
     <p class="INFO">In order to get the module running, you have to modify the MIDIbox64 setup. Open the main.asm and change following options:</p><p>
     </p><pre><tt>
#define DEFAULT_ENABLE_AOUT 1
#define DEFAULT_NUMBER_AOUTS 8
#define DEFAULT_ENABLE_AMUX 1
     </tt></pre>
     <p class="INFO">Thereafter rebuild the application like described <a href="howto_tools_gpasm.html">here</a>.</p><p>
  </p></dd>
</dl>

<dl>
  <dt><h2>  Latest News </h2></dt>
  <dd>
     <p class="INFO">Currently SmashTV (<a href="http://mbhp.coinoptech.com" target="_blank">http://mbhp.coinoptech.com</a>) creates an alternative layout with much less (or maybe without any) bridges!</p>
  </dd>
</dl>

<!-- FOOTER -->
