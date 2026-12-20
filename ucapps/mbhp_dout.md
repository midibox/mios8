<!-- HEADER 3 MBHP DOUT Module -->

# MIDIbox Hardware Platform, Digital OUT Module

<div><img src="mbhp/mbhp_dout_r5.jpg" width="500" height="228"></div>

The DOUT module comes with multiple serial registers 74HC595; every register provides 8 digital outputs, which are updated with the latch enable signal RCLK and shifted out with the clock signal SCLK. The advantage of using such shift registers is, that they can be cascaded to a long chain without the need of more than 5 cables to the core module. The DOUT board has been designed on a way which allows to cascade not only the ICs on the board, but also several DOUT modules. But note that it depends on the firmware how much outputs are processed by the core module:
- MIOS8 based applications typically allow to cascade up to 4 modules (=16 DOUT SRs), makes up to 128 digital outputs
- MIOS32 based applications typically allow to cascade up to 8 modules (=32 DOUT SRs), makes up to 256 digital outputs

Some applications also allow to scan the shift registers in a so called "matrix" configuration. E.g. a 8x8 matrix (which is driven by a two DOUT SRs) can drive up to 64 LEDs, a 16x16 matrix could drive up to 256 LEDs. But normally 8x8 matrices are perferred due to higher duty cycle: 8x8 matrices make LED visible at 12.5% of the time which is normally bright enough, 16x16 matrices make LED visible at only 6.2% of the time which is mostly too dark!.

**Please note:** due to historical reasons, the "first LED" is usually located at D7 of an output connector, while on a [MBHP_DIN](mbhp_din.html) module the "first button" is located at D0 of an output connector. See also <a href="https://www.midibox.org/dokuwiki/doku.php?id=din_dout_pintable" target="_blank">this Wiki page</a>. This might be confusing, on the other hand changing these assignments for newer MIDIbox projects might confuse users even more! Therefore please bear with me that this assignment won't be changed anymore (it also has layout advantages)!
<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <p class="DESC"><b>Note:</b> To reduce effort only the DOUTX4 variant is available at <a href="https://www.mikes-elektronikseite.de" target="_blank">Mikes PCB shop</a> and <a href="https://modularaddict.com/manufacturer/midibox" target="_blank">Modular Addict's MIDIbox Shop</a>. If you don't want to etch the modules by yourself, just use the DOUTX4 and stuff just only the ICs which are really required.</p>
  <dd><table border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1">PCB data, can be viewed, modified and converted with <a href="https://www.cadsoft.de/download.htm" target="_blank">Eagle Light</a>. The .pdf based schematic has been created with <a href="https://opencircuitdesign.com/xcircuit" target="_blank">xcircuit</a>. There are no special eagle schematics available, since components have been netlisted in the .brd file directly!</td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data (old PCB)</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view (old PCB)</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DOUTX4_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4.pdf">mbhp_doutx4.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_v1.brd">mbhp_doutx4_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4.gif">mbhp_doutx4.gif</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DOUTX3_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx3.pdf">mbhp_doutx3.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx3_v1.brd">mbhp_doutx3_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx3_v1.gif">mbhp_doutx3.gif</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DOUTX2_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx2.pdf">mbhp_doutx2.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx2_v2.brd">mbhp_doutx2_v2.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx2_v2.gif">mbhp_doutx2.gif</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DOUTX1_V2</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx1.pdf">mbhp_doutx1.pdf</a></td>
      <td class="TABCOLOR2">(normaly built on veroboard)</td>
      <td class="TABCOLOR2">(normaly built on veroboard)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DOUT_MTC_V1</i></td>
      <td class="TABCOLOR2">similar to DOUTX4</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dout_mtc_v1.brd">mbhp_dout_mtc_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dout_mtc_v1.gif">mbhp_dout_mtc.gif</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data (revised PCB)</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view (revised PCB)</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DOUTX4_R5</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_r5.pdf">mbhp_doutx4_r5.pdf</a></td>
      <td class="TABCOLOR2">ask SmashTV</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dout_r5_detail.jpg">mbhp_dout_r5_detail.jpg</a></td>
    </tr>
  </table></dd>
  <dd><table border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td colspan="4" class="TABCOLOR1"><span class="fs-medium">Additional informations</span></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>File</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Size</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_orderlist.txt">mbhp_doutx4_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist for old layout</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_r5_orderlist.txt">mbhp_doutx4_r5_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist for SmashTV layout</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_32leds.pdf">mbhp_doutx4_32leds.pdf</a></td>
      <td class="TABCOLOR2">16k</td>
      <td class="TABCOLOR2">How to connect 32 LEDs (old PCB)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx1_reed_relays.pdf">mbhp_doutx1_reed_relays.pdf</a></td>
      <td class="TABCOLOR2">9k</td>
      <td class="TABCOLOR2">How to connect Reed Relays to a DOUT module (old PCB) - see also <a href="mbhp/mbhp_doutx1_reed_relays.jpg">this photo</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_ledrings.pdf">mbhp_doutx4_ledrings.pdf</a></td>
      <td class="TABCOLOR2">31k</td>
      <td class="TABCOLOR2">How to connect 16 LED-rings (old PCB)<br>Note: a 16x16 LED matrix configuration leads to bad LED brightness - a 8x16 matrix configuration is recommended today!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_doutx4_mtc.pdf">mbhp_doutx4_mtc.pdf</a></td>
      <td class="TABCOLOR2">12k</td>
      <td class="TABCOLOR2">How to connect 8 LED-digits for the MTC display of <a href="midimon.html">MIDImon</a> (old PCB)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dout_8x8leds.pdf">mbhp_dout_8x8leds.pdf</a></td>
      <td class="TABCOLOR2">18k</td>
      <td class="TABCOLOR2">How to connect a 8x8 LED matrix (new PCB)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dout_8x16leds.pdf">mbhp_dout_8x16leds.pdf</a></td>
      <td class="TABCOLOR2">18k</td>
      <td class="TABCOLOR2">How to connect a 8x16 LED matrix (new PCB) - can also be used for LED rings (8x16 matrix is recommended instead of 16x16 for best brightness)</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the DOUTX4 module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">Interface to CORE:J8 (if LEDs are used). DOUTX4:J1 provides two power pins for 5V/0V, the serial clock, the latch enable and the serial input of the register chain.<br>This port can also be connected with J2 of another DOUTX module.<br>
      The revised PCB layout from SmashTV uses a 2-row DIL Header instead to simplify the connection to the J8/9 connector of the core module.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">Interface to another DOUTX4 module. DOUTX4:J2 provides nearly the same pins like J1, just only the serial input of the first IC is replaced by the serial output of the last IC.<br>This port can be connected with J1 of the next DOUTX module.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3-J6</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">These are the digital output lines, every connector comes with 8 of them and an additional pin for ground. See <a href="mbhp/mbhp_doutx4_32leds.pdf">mbhp_doutx4_32leds.pdf</a> as an example how to connect LEDs to these pins, and <a href="mbhp/mbhp_doutx4_ledrings.pdf">mbhp_doutx4_ledrings.pdf</a> how to connect LED rings.<br>
</td>
      The revised PCB layout from SmashTV uses 2-row DIL headers instead so that buttons can be easily connected via 2-row DIL sockets.
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
   <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Part Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Value</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC1, IC2, IC3, IC4</td>
      <td class="TABCOLOR2">74HC595</td>
      <td class="TABCOLOR2">The digital output shift registers</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R1-R32</td>
      <td class="TABCOLOR2">220</td>
      <td class="TABCOLOR2">These resistors are required if LEDs should be driven with the output, just to limit the current through the LEDs. If you are using the DOUT module with a MIDIO128, and would like to drive additional logic chips instead of LEDs, these resistors are not required and can be replaced by bridges.<br>If the module is used to drive the LED-Rings of MIDIbox16E, R1-R16 have to be replaced by bridges, see also <a href="mbhp/mbhp_doutx4_ledrings.pdf">mbhp_doutx4_ledrings.pdf</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C1-C4</td>
      <td class="TABCOLOR2">100nF</td>
      <td class="TABCOLOR2">The additional bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 74HC595 as possible.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J*</td>
      <td class="TABCOLOR2">*</td>
      <td class="TABCOLOR2">All connectors are optional, the cables can also be soldered directly into the board. Otherwise I suggest SIL headers (header sockets), known from PC motherboards. They are cheap and usefull.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">DIL</td>
      <td class="TABCOLOR2">SOCKETS</td>
      <td class="TABCOLOR2">Don't forget to buy sockets for the shift registers. 4 * 16 pin DIL sockets are required for the old PCB layout, resp. 4 2x5 DIL sockets for the SmashTV layout.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <p class="DESC">This soldering guide explains how to build a DOUT module based on the revised layout from <a href="https://modularaddict.com/manufacturer/midibox" target="_blank">SmashTV</a>. If you want to build a DOUT module based on the old layout (e.g. from <a href="https://www.mikes-elektronikseite.de" target="_blank">Mike</a>) please continue at <a href="mbhp_dout_oldpcb.html">this page</a>.</p>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_dout_r5_2.jpg" width="280" height="139" border="0" alt="It's always a good idea to start with the smallest components to simplify mounting."></td>
      <td class="TABCOLOR2">It's always a good idea to start with the smallest components to simplify mounting.<br>
So, start with the caps:
<ul>
<li>C1-C4: 100 nF
</li></ul>
    </td></tr>
    <tr>
      <td><img src="mbhp/mbhp_dout_r5_3.jpg" width="280" height="143" border="0" alt="Continue with the 4 IC sockets."></td>
      <td class="TABCOLOR2">Continue with the 4 IC sockets.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_dout_r5_4.jpg" width="280" height="142" border="0" alt="And then solder the resistors - here I'm using the nice 8x220 Ohm arrays (which look like ICs)."></td>
      <td class="TABCOLOR2">And then solder the resistors - here I'm using the nice 8x220 Ohm arrays (which look like ICs). Unfortunately they are only available at <a href="https://www.mouser.com" target="_blank">Mouser</a> (652-4116R-1LF-220). Alternatively mount 32 discrete 220 Ohm resistors (not shown here).</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_dout_r5_5.jpg" width="280" height="132" border="0" alt="Thereafter mount the 2x5 SIL headers."></td>
      <td class="TABCOLOR2">Thereafter mount the 2x5 SIL headers. As you can see, we are using "polarized" headers for J1 and J2, and DIL headers for J3-J6, so that the silkscreen (which shows the pin names) won't be hidden. It's your personal choice to use "polarized" headers for these connections as well.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_dout_r5_6.jpg" width="280" height="129" border="0" alt="Finally put the 74HC595 ICs into the sockets."></td>
      <td class="TABCOLOR2">Finally put the 74HC595 ICs into the sockets. Your module is now ready for use!</td>
    </tr>
    <tr>
      <td colspan="2" class="TABCOLOR2"><img src="mbhp/mbhp_dout_r5_chain.jpg" width="500" height="290" border="0" alt=""><br>
      Two cascaded DOUTX4 modules connected to J8/9 of a <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module with selfmade IDC cables.</td>
    </tr>
    <tr>
      <td colspan="2" class="TABCOLOR2"><img src="mbhp/mbhp_dindout_r5_chain.jpg" width="500" height="268" border="0" alt=""><br>
      Two cascaded <a href="mbhp_din.html">DINX4</a> and two DOUTX4 modules connected to J8/9 of a <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module with selfmade IDC cables.<br>
      <a href="mbhp/mbhp_dindout_cable.jpg">This picture</a> gives you a more detailed view of the special (selfmade) Y cable which has one additional DIL socket at the middle so that the DIN and DOUT chain can be connected to the J8/9 connector of the core module.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<!-- FOOTER -->
