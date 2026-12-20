<!-- HEADER 3 MBHP DIN Module -->

# MIDIbox Hardware Platform, Digital IN Module

<div><img src="mbhp/mbhp_din_r5.jpg" width="500" height="229"></div>

The DIN module comes with multiple serial registers 74HC165; every register (SR) provides 8 digital inputs, which are sampled with the latch enable signal LD and shifted out with the clock signal CLK. The advantage of using such shift registers is, that they can be cascaded to a long chain without the need of more than 5 cables to the core module. The DIN board has been designed on a way which allows to cascade not only the ICs on the board, but also several DIN modules. But note that it depends on the firmware how much inputs are processed by the core module:
- MIOS8 based applications typically allow to cascade up to 4 modules (=16 DIN SRs), makes up to 128 digital inputs
- MIOS32 based applications typically allow to cascade up to 8 modules (=32 DIN SRs), makes up to 256 digital inputs

Some applications also allow to scan the shift registers in a so called "matrix" configuration. E.g. a 8x8 matrix (which is driven by a single DOUT SR and captured by a single DIN SR) can scan up to 64 buttons, a 16x16 matrix could scan up to 256 buttons. But normally 8x8 matrices are perferred due to lower latency.
<dl>
  <dt><h2>  Download </h2></dt>
  <dd>
  <p class="DESC"><b>Note:</b> To reduce effort only the DINX4 variant is available at <a href="https://www.mikes-elektronikseite.de" target="_blank">Mikes PCB shop</a> and <a href="https://modularaddict.com/manufacturer/midibox" target="_blank">Modular Addict's MIDIbox Shop</a>. If you don't want to etch the modules by yourself, just use the DINX4 and stuff just only the ICs which are really required.</p>
  <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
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
      <td class="TABCOLOR2"><i>MBHP_DINX4_V2</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4.pdf">mbhp_dinx4.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_v2.brd">mbhp_dinx4_v2.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4.gif">mbhp_dinx4.gif</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DINX3_V1</i></td>
      <td class="TABCOLOR2">similar to DINX4</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx3_v1.brd">mbhp_dinx3_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx3_v1.gif">mbhp_dinx3.gif</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DINX2_V1</i></td>
      <td class="TABCOLOR2">similar to DINX4</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx2_v1.brd">mbhp_dinx2_v1.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx2_v1.gif">mbhp_dinx2.gif</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DINX1_V2</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx1.pdf">mbhp_dinx1.pdf</a></td>
      <td class="TABCOLOR2">(normaly built on veroboard)</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx1.jpg">mbhp_dinx1.jpg</a></td>
    </tr>
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data (revised PCB)</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view (revised PCB)</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_DINX4_R5</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_r5.pdf">mbhp_dinx4_r5.pdf</a></td>
      <td class="TABCOLOR2">ask SmashTV</td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_din_r5_detail.jpg">mbhp_din_r5_detail.jpg</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_orderlist.txt">mbhp_dinx4_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist for old layout</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_r5_orderlist.txt">mbhp_dinx4_r5_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist for SmashTV layout</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_32buttons.pdf">mbhp_dinx4_32buttons.pdf</a></td>
      <td class="TABCOLOR2">16k</td>
      <td class="TABCOLOR2">How to connect 32 buttons (old PCB)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_16enc.pdf">mbhp_dinx4_16enc.pdf</a></td>
      <td class="TABCOLOR2">16k</td>
      <td class="TABCOLOR2">How to connect 16 rotary encoders (old PCB)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_dinx4_16enc_alps_stec16b03.pdf">mbhp_dinx4_16enc_alps_stec16b03.pdf</a></td>
      <td class="TABCOLOR2">16k</td>
      <td class="TABCOLOR2">Same for ALPS STEC16B rotary encoders (old PCB)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_din_8x8buttons.pdf">mbhp_din_8x8buttons.pdf</a></td>
      <td class="TABCOLOR2">23k</td>
      <td class="TABCOLOR2">How to connect a 8x8 Button matrix (new PCB, requires also a MBHP_DOUTX4 or MBHP_DIO_MATRIX module)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_din_8x16buttons.pdf">mbhp_din_8x16buttons.pdf</a></td>
      <td class="TABCOLOR2">23k</td>
      <td class="TABCOLOR2">How to connect a 8x16 Button matrix (new PCB, requires also a MBHP_DOUTX4 or MBHP_DIO_MATRIX module)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/alps_stec16b03.lbr">alps_stec16b03.lbr</a></td>
      <td class="TABCOLOR2">3k</td>
      <td class="TABCOLOR2">Eagle Library for Alps STEC16B03, provided by Jack (you can contact him via PM in the <a href="https://forum.midibox.org" target="_blank">Forum</a>)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_din_touchsensors.pdf">mbhp_din_touchsensors.pdf</a></td>
      <td class="TABCOLOR2">4k</td>
      <td class="TABCOLOR2">connection diagram for the touch sensors (old PCB, only supported by MIOS8, not supported by MIOS32!)</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the DINX4 module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">Interface to CORE:J9. DINX4:J1 provides two power pins for 5V/0V, the serial clock, the latch enable and the serial output of the register chain.<br>This port can also be connected with J2 of another DINX module.<br>
      The revised PCB layout from SmashTV uses a 2-row DIL Header instead to simplify the connection to the J8/9 connector of the core module.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">Interface to another DINX4 module. DINX4:J2 provides nearly the same pins like J1, just only the serial output of the first IC is replaced by the serial input of the last IC.<br>This port can be connected with J1 of the next DINX module.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3-J9</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">These are the digital input lines, every connector comes with 4 of them and an additional pin for ground. See <a href="mbhp/mbhp_dinx4_32buttons.pdf">mbhp_dinx4_32buttons.pdf</a> as an example how to connect buttons to these pins, and <a href="mbhp/mbhp_dinx4_16enc.pdf">mbhp_dinx4_16enc.pdf</a> how to connect rotary encoders.<br>
      The revised PCB layout from SmashTV uses 2-row DIL headers instead so that buttons can be easily connected via 2-row DIL sockets.</td>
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
      <td class="TABCOLOR2">74HC165</td>
      <td class="TABCOLOR2">The digital input shift registers</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R1-R32</td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">These pull-up resistors are required if buttons are connected to the digital inputs. They ensure that the pins are supplied by defined voltage levels when a button is not closed (pressed). If you are using the DIN module with a MIDIO128, you maybe want to drive the pins "high-active" (which means: +5V = on, 0V = off). In this case please solder the two red isolated cables not to 5V, but to 0V (Vss), so that the resistors act as pull-downs.<br><b>Your MIDIbox will send a lot of random MIDI traffic without these pull-ups, so don't miss them!</b></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C1-C4</td>
      <td class="TABCOLOR2">100nF</td>
      <td class="TABCOLOR2">The additional bypass caps have to be placed on the bottom side of the PCB, as close to the +5V power input of the 74HC165 as possible.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R33-R36</td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">4 additional pull-up resistors. They ensure a defined level if an IC is not plugged into the socket.<br><b>Your MIDIbox will send a lot of random MIDI traffic without these pull-ups, so don't miss them!</b></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J*</td>
      <td class="TABCOLOR2">*</td>
      <td class="TABCOLOR2">All connectors are optional, the cables can also be soldered directly into the board. Otherwise I suggest SIL headers (header sockets), known from PC motherboards. They are cheap and usefull.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">DIL</td>
      <td class="TABCOLOR2">SOCKETS</td>
      <td class="TABCOLOR2">Don't forget to buy sockets for the shift registers. 8 * 5 pin DIL sockets are required for the old PCB layout, resp. 4 2x5 DIL sockets for the SmashTV layout.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <p class="DESC">This soldering guide explains how to build a DIN module based on the revised layout from <a href="https://modularaddict.com/manufacturer/midibox" target="_blank">SmashTV</a>. If you want to build a DIN module based on the old layout (e.g. from <a href="https://www.mikes-elektronikseite.de" target="_blank">Mike</a>) please continue at <a href="mbhp_din_oldpcb.html">this page</a>.</p>
  <dd><table cellspacing="0" cellpadding="0">
    <tr>
      <td><img src="mbhp/mbhp_din_r5_2.jpg" width="280" height="139" border="0" alt="It's always a good idea to start with the smallest components to simplify mounting."></td>
      <td class="TABCOLOR2">It's always a good idea to start with the smallest components to simplify mounting.<br>
So, start with the caps and resistor arrays:
<ul>
<li>8 5x10k resistor arrays (resp. discrete 36x10k resistors if you don't use resistor arrays)
</li><li>C1-C4: 100 nF
</li></ul>
    </td></tr>
    <tr>
      <td><img src="mbhp/mbhp_din_r5_3.jpg" width="280" height="143" border="0" alt="Continue with the 4 IC sockets."></td>
      <td class="TABCOLOR2">Continue with the 4 IC sockets.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_din_r5_4.jpg" width="280" height="136" border="0" alt="Thereafter mount the 2x5 SIL headers."></td>
      <td class="TABCOLOR2">Thereafter mount the 2x5 SIL headers. As you can see, we are using "polarized" headers for J1 and J2, and DIL headers for J3-J6, so that the silkscreen (which shows the pin names) won't be hidden. It's your personal choice to use "polarized" headers for these connections as well.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_din_r5_5.jpg" width="280" height="130" border="0" alt="Finally put the 74HC165 ICs into the sockets."></td>
      <td class="TABCOLOR2">Finally put the 74HC165 ICs into the sockets. Your module is now ready for use!</td>
    </tr>
    <tr>
      <td colspan="2" class="TABCOLOR2"><img src="mbhp/mbhp_din_r5_chain.jpg" width="500" height="268" border="0" alt=""><br>
      Two cascaded DINX4 modules connected to J8/9 of a <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module with selfmade IDC cables.</td>
    </tr>
    <tr>
      <td colspan="2" class="TABCOLOR2"><img src="mbhp/mbhp_dindout_r5_chain.jpg" width="500" height="268" border="0" alt=""><br>
      Two cascaded DINX4 and two <a href="mbhp_dout.html">DOUTX4</a> modules connected to J8/9 of a <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a> module with selfmade IDC cables.<br>
      <a href="mbhp/mbhp_dindout_cable.jpg">This picture</a> gives you a more detailed view of the special (selfmade) Y cable which has one additional DIL socket at the middle so that the DIN and DOUT chain can be connected to the J8/9 connector of the core module.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<!-- FOOTER -->
