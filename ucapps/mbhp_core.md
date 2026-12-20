<!-- HEADER 3 MBHP PIC based Core Module -->

# MIDIbox Hardware Platform, PIC based Core Module

<div><img src="mbhp/mbhp_core_v3.jpg" width="550" height="400"></div>

The core module is the brain of most projects which are based on the MIDIbox hardware platform. Upcoming applications (which are currently under development) will use the [32bit version](mbhp_core_lpc17.html).

Main part of this module is the PIC18F452, a microcontroller manufactured by <a href="https://www.microchip.com" target="_blank">Microchip</a>. It is clocked at 40 MHz (externaly with a 10 MHz crystal) and offers enough performance to handle analog and digital modules with latencies below 1ms. The PIC is a "system on chip" (SoC), this means, it contains not only a CPU, but also an integrated 32k flash program memory, 1536 bytes data memory, 256 bytes data EEPROM, and a lot of usefull peripherals like AD-converter and UART (for MIDI). I decided to use PIC controllers for my MIDI applications many years ago, and I stayed by this product family because of the low prices and worldwide availability for hobbyists. In distance to other (more modern) microcontrollers, the PIC is easy to program, requires no external memories, is almost non-destroyable and comes in a handy DIP package, so that also electronic beginners can work with this chip without the danger of damaging small SMD pins within some seconds with their soldering iron.

Please note that the memory intensive projects [MIDIbox SEQ V3](midibox_seq.html)/[MIDIbox 808](midibox_808.html) require a PIC18F4620, and [MIDIbox SID V2](midibox_sid.html) a PIC18F4685 instead of PIC18F452. These are pin compatible devices.

If you are planning to program your own application, it's recommended to use a PIC18F452 for highest compatibility with existing MIDIboxes, a <a href="https://www.midibox.org/dokuwiki/doku.php?id=mios_pic18f4620" target="_blank">PIC18F4620</a> for RAM intensive projects (64k flash, 1k EEPROM, 3968 bytes RAM), or a <a href="https://www.midibox.org/dokuwiki/doku.php?id=mios_pic18f4685" target="_blank">PIC18F4685</a> for code intensive projects (96k flash, 1k EEPROM, but only 3328 bytes RAM - provides CAN interface), or to go for the brand new [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module, which gets use of a LPC1769 microcontroller (512k flash, 64k RAM - provides integrated USB interface, Ethernet and much more!).
<dl>
   <dt><h2>  MBHP_CORE_V3 </h2></dt>
   <dd>
<p class="DESC">In the meantime, the core module has reached it's third version. There are some minor improvements in the circuit and layout. However, the old modules can still be used. For the convenience of users who haven't populated an old board yet, a <a href="mbhp_core_old.html">special webpage</a> has been created which contains the old documentation.</p>
  </dd>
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
      <td class="TABCOLOR2"><i>MBHP_CORE_V3</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_v3.pdf">mbhp_core_v3.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_v3.brd">mbhp_core_v3.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_v3.gif">mbhp_core_v3.gif</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_orderlist.txt">mbhp_core_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the core module:</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Connection to a powersupply unit (PSU). A 7V-10VAC transformer, or a wall adapter could be used. At least 500 mA is recommended, especially if a backlit display is connected, but MIDIfilter and MIDImerger work also with ca. 100 mA. AC or DC doesn't matter, since the rectifier behind J1 converts to DC anyhow. Also the polarity has not to be taken into account. </td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2"><b>When used as +5V output:</b> to supply other core modules in a multiprocessor environment, so that you only have to mount the parts for the power supply (X1, IC3, C5, C6) on one core module. <b>Restriction:</b> the 7805 gets very hot when it delivers currents above 500 mA, so only core modules without backlit display like MIDIO128, MIDImerger, MIDIfilter should be supplied over this port.<br>
      <b>When used as +5V input: </b> for supplying from J2 of another core module, or from an external stabilized Power Supply Unit (PSU). In both cases the voltage regulator (IC3) should not be connected, also the rest of the voltage stabilization circuit between J1 and J2 (X1, C5, C6) can be left out. If the core module (and all connected modules to this branch) drains more than 100 mA, it's recommended to mount C5 directly to J2 (a small cable between the outer soldering pads of the left-out 7805 will do this).<br><b>Please note</b> that supplying multiple core modules from one "main" core is only recommended if the overall circuit doesn't consume more than ca. 500 mA, otherwise the 7805 will get too hot! Especially if LEDs and/or LCDs with backlight are connected to all cores, it's better to spent one 7805 for each core.<br>
Examples for J2 wiring can be found in the <a href="mbhp/mbhp_4xsid_c64_psu_optimized.pdf">SID interconnection diagram</a> and in the <a href="midibox_lc/midibox_ng_switching_psu.pdf">MIDIbox LC PSU example</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">obsolete since v3</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">Interface to the <a href="mbhp_bankstick.html">BankStick</a>, to MBHP_IIC_* modules like <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a>, and to the <a href="midimerger.html">second MIDI IN port for MIDImerger</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">Analog sources (like pots) can be connected to this port (8 pots maximum). If multiplexed via <a href="mbhp_ain.html">AIN module</a>, up to 64 pots can be scanned. Remember that <a href="http://www.ucapps.de/mbhp/auaimbctg.pdf">All unused analog inputs must be conncted to ground</a>. There are also some application which use this pin as digital in- or output (mostly described in REAMDE.txt or setup_*.asm file)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J6</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">Interface to the <a href="mbhp_ain.html">AIN module</a> for MIDIbox64 and MIDIbox64E</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J7</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">Interface to the <a href="mbhp_mf.html">MF module</a>, sometimes also used for the <a href="mbhp_aout.html">MBHP_AOUT</a> or <a href="mbhp_aout_lc.html">MBHP_AOUT_LC</a> module.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J8</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">Interface to the <a href="mbhp_dout.html">DOUT module</a> chain.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J9</td>
      <td class="TABCOLOR2">5</td>
      <td class="TABCOLOR2">Interface to the <a href="mbhp_din.html">DIN module</a> chain.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J10</td>
      <td class="TABCOLOR2">8</td>
      <td class="TABCOLOR2">Interface to application specific module extensions like the <a href="mbhp_sid.html">SID module</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J11</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">Provides the MIDI IO at TTL level, interface to the <a href="mbhp_ltc.html">LED/Thru/COM module</a>. Can also be used to cascade multiple core modules in a MIDI chain (see <a href="midibox_link.html">MIDIbox Link</a>). <b>Note:</b> It's possible to distribute the Tx (MIDI Out) signal to multiple cores, but it isn't allowed to connect more than one Tx output to a Rx input. Instead, a <a href="midimerger.html">MIDImerger</a> is necessary to combine multiple MIDI IN sources.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J12</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">MIDI OUT port. See the schematic, how to connect a MIDI socket to this port.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J13</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">MIDI IN port. See the schematic, how to connect a MIDI socket to this port.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J14</td>
      <td class="TABCOLOR2">1</td>
      <td class="TABCOLOR2">used by <a href="mios.html">MIOS</a> as touch sensor strobe line. Sometimes also used for debugging purposes.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J15</td>
      <td class="TABCOLOR2">16</td>
      <td class="TABCOLOR2">Interface to a <a href="mbhp_lcd.html">LC display module</a>.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Used Components </h2></dt>
   <dd>
<p class="DESC">Here a list of the used components. A complete orderlist for <a href="https://www.reichelt.de" target="_blank">Reichelt</a> can be found <a href="mbhp/mbhp_core_orderlist.txt">here</a>, Mouser partlist for the US: see <a href="http://mbhp.coinoptech.com" target="_blank">SmashTV's Website</a>, if you have a orderlist for a distributor on your country, feel free publish it on this page!</p>
  <dd><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Part Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Value</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC1</td>
      <td class="TABCOLOR2">PIC18F452 (or PIC18F4620 or PIC18F4685)</td>
      <td class="TABCOLOR2">The PIC microcontroller, which is running under <a href="mios.html">MIOS</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C1, C2, Q1</td>
      <td class="TABCOLOR2">2*33pF<br>10 MHz for PIC18F* derivatives</td>
      <td class="TABCOLOR2">The resonant circuit for the internal oscillator of the PIC. <b>Note:</b> a 10 MHz crystal with <i>parallel cut</i> has to be used. There are also crystals for serial resonant circuits available (mostly used in radio applications) which will not deliver the correct frequency in connection with the PIC oscillator.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R1</td>
      <td class="TABCOLOR2">100</td>
      <td class="TABCOLOR2">This resistor connects the low-active reset input of the PIC (MCLR#) with +5V. During power-on, a "slow" flank on this input guarantees that the PIC will be reset correctly. You can plug a Reset button to the PIC if you want, this button has to be connected between the MCLR#-Pin and Vss (ground). In this case, the resistor avoids a short during reset.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R2, R12</td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2">These 1k Resistors to +5V (Pull-Up) are necessary for the IIC interface. Without this resistor the MIDIbox could hang up, frequently reset or send invalid MIDI data once it tries to access an IIC device - therefore please never omit these parts!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R3</td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">not really necessary ,-)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">T1</td>
      <td class="TABCOLOR2">BC337</td>
      <td class="TABCOLOR2">controls the current through the LCD backlight</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R4</td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2">protects the base of the BC337 from high currents.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">P1</td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">With this trimmpot the backlight luminance can be controlled.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">P2</td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">This trimmpot controlls the LCD contrast</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC2</td>
      <td class="TABCOLOR2">6N138</td>
      <td class="TABCOLOR2">Every MIDI device comes with such an optocoupler which isolates the MIDI Input from the device on the other side, just to avoid any damage.<br>For the case that you don't find a 6N138, you can also use a 6N139 (it's pin compatible). Also the 6N136 has been sucessfully tested, but it requires a <a href="mbhp/mbhp_core_6n136_variant.jpg">modification</a> in the circuit (thanks Arto for testing!)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R5, R6</td>
      <td class="TABCOLOR2">5.6k, 1.2k</td>
      <td class="TABCOLOR2">Pull-Ups/Downs for the optocoupler, values suggested by Bjorn Julin.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">D1</td>
      <td class="TABCOLOR2">1N4148</td>
      <td class="TABCOLOR2">Protection diode for the MIDI Input which avoids damage on the optocoupler if the MIDI In pins are swapped by fault.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R7, R8, R11</td>
      <td class="TABCOLOR2">220</td>
      <td class="TABCOLOR2">protection resistors for the MIDI ports, they limits the current if the MIDI ports are shortened by fault.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">R9, R10</td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">Pull-Ups for digital inputs, they ensure defined signals if the <a href="mbhp_din.html">DIN modules</a> are not connected.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">IC3</td>
      <td class="TABCOLOR2">7805</td>
      <td class="TABCOLOR2">A voltage regulator which regulates the incoming voltage to clean 5V independent from the current load and temperature. It allows over 1.0A load current if adequate heat sinking is provided, without heater up to 500mA are ok.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C5, C6</td>
      <td class="TABCOLOR2">2200uF, 330nF</td>
      <td class="TABCOLOR2">For ripple rejection on the input side of the regulator.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C3, C4</td>
      <td class="TABCOLOR2">10uF, 100nF</td>
      <td class="TABCOLOR2">For ripple rejection on the circuit side.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">C7, C8</td>
      <td class="TABCOLOR2">100nF</td>
      <td class="TABCOLOR2">The additional bypass caps have to be placed on the bottom side of the PCB, as close to the power pins of the PIC as possible.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">X1</td>
      <td class="TABCOLOR2">B40C800</td>
      <td class="TABCOLOR2">A bridge rectifier for 40V/800mA in a round package. Normaly such a rectifier is only necessary if the board is supplied with AC, but it is recommended to use it also with DC in order to prevent damage if the power lines are twisted. Optionally this rectifier can be replaced by 4 1N4001 diodes like shown in the circuit diagram.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J*</td>
      <td class="TABCOLOR2">*</td>
      <td class="TABCOLOR2">All connectors are optional, the cables can also be soldered directly into the board. Otherwise I suggest SIL headers (header sockets), known from PC motherboards. They are cheap and usefull.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">DIL</td>
      <td class="TABCOLOR2">SOCKETS</td>
      <td class="TABCOLOR2">Don't forget to buy sockets for the PIC and the optocoupler. The PIC requires a 40 pin DIL socket, the optocoupler a 8 pin DIL socket.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">MIDI</td>
      <td class="TABCOLOR2">SOCKETS</td>
      <td class="TABCOLOR2">2 MIDI sockets are required for MIDI In/Out.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Programming the PIC </h2></dt>
  <dd>
    <p class="DESC">The PIC microcontroller needs a firmware, at least the:
</p><ul class="DESC">
  <li>Primary Bootstrap loader
  </li><li>MIOS (which also includes the secondary bootstrap loader)
  </li><li>MIOS Application
</li></ul>
<p class="DESC">Today (anno 2015) it became difficult to DIY a PIC programming device, since historic programmer solutions rely on a RS232 (such as <a href="mbhp_jdm.html">MBHP_JDM</a>) or LPT port (such as <a href="mbhp_burner.html">MBHP_BURNER</a>), which isn't available on modern PCs anymore. There are USB based solutions, but they are not straightforward to build and error prone.</p>
<p class="DESC">Therefore here an updated list of recommended options:
</p><ul class="CL">
  <li>buy a pre-programmed PIC from <a href="http://midibox-shop.com" target="_blank">SmashTV</a> or <a href="https://www.mikes-elektronikseite.de/" target="_blank">Mike</a>
  </li><li>contact TK (the author of this page) in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum via PM</a> (higher lead time of up to 1 month, but can program the PIC + install MIOS and the application)
  </li><li>buy a PICkist2 (clone). See also <a href="mios_bootstrap_experts.html" target="_blank">this page</a>. But this option only makes sense if you plan to program multiple PICs in future.
</li></ul>
<p class="DESC">Typically the bootloader will be programmed into the PIC. Thereafter MIOS and the MIOS application have to be installed via <a href="mios_studio.html">MIOS Studio</a>. See also <a href="mios_bootstrap_newbies.html">this page</a> for more informations. This requires a reliable MIDI interface, in best case one of the interfaces listed <a href="https://www.midibox.org/dokuwiki/doku.php?id=midi_interface_whitelist" target="_blank">Whitelist</a> and none of the <a href="https://www.midibox.org/dokuwiki/doku.php?id=midi_interface_blacklist" target="_blank">Blacklist</a>!</p>
<p class="DESC">For those who find this too scary: consider to build one of the more modern core modules (such as <a href="mbhp_core_stm32f4.html">MBHP_CORE_STM32F4</a>) which come with an integrated programmer, and can be updated via USB MIDI. Or contact TK in the <a href="https://forum.midibox.org" target="_blank">MIDIbox Forum via PM</a> (higher lead time of up to 1 month, but can program the PIC + install MIOS and the application based on your request).
  </p></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2">
    <tr>
      <td><img src="mbhp/mbhp_core_v3_1.jpg" width="280" height="358" border="0" alt="Start with soldering the 4 bridges which save you from creating a 2-layer board."></td>
      <td class="TABCOLOR2">Start with soldering the 4 bridges which save you from creating a 2-layer board. You can use the cutted legs of caps and resistors, before you throw them away after you finished all the modules! :-)<br>The 1k resistor R12 should also be soldered very early, because it will be covered by the 40 pin socket later.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_v3_2.jpg" width="280" height="366" border="0" alt="Start with mounting the parts."></td>
      <td class="TABCOLOR2">Start with mounting the parts.<br>Please keep in mind, that for the electrolytic caps C5 and C4, for the diode D1, for the transistor T1 and for the two ICs (PIC and optocoupler) you have to take the polarity into account. If you are unsure, just compare the schematic, or open the .brd file with Eagle.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_v3_3.jpg" width="280" height="341" border="0" alt="The 7805 can be bended a little like shown at this picture."></td>
      <td class="TABCOLOR2">The 7805 can be bended a little like shown at this picture. This is required, if you are using a DIL plug for the LCD socket J8</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_v3_4.jpg" width="280" height="353" border="0" alt="Two isolated cables have to be added at the bottom of the PCB (see also quickview)."></td>
      <td class="TABCOLOR2">Two isolated cables have to be added at the bottom of the PCB (see also <a href="mbhp/mbhp_core_v3.gif">quickview</a>). They are only required by special modules (e.g. IIC devices, SID module). So long you are sure, that the uploaded programs will never access such devices, then you can left these bridges out.</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_v3_5.jpg" width="280" height="288" border="0" alt="Apply power to the module after all parts except the PIC and the optocoupler are mounted."></td>
      <td class="TABCOLOR2">Apply power to the module after all parts except the PIC and the optocoupler are mounted. Check the voltage levels between the most important pins with a multimeter (analog or digital doesn't matter) before plugging the PIC and the 6N138 into the socket:<br>
IC1:MCLR(1) - IC1:Vss(12) = 5V<br>
IC1:Vdd(11) - IC1:Vss(12) = 5V<br>
IC1:Vdd(32) - IC1:Vss(31) = 5V<br>
IC2(8) - IC2:(5) = 5V</td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_v3_6.jpg" width="280" height="363" border="0" alt="A picture of a finished board - you will notice some differences between this and the other core modules at my website, this..."></td>
      <td class="TABCOLOR2">A picture of a finished board - you will notice some differences between this and the other core modules at my website, this is because I've built a lot of variations in the meantime.<br>The picture shows the latest version.<br>
      The next step is to <a href="mios_bootstrap.html">upload MIOS</a>, and if this doesn't work, to <a href="howto_debug_midi.html">troubleshoot your MIDI connections</a>.</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Cable Soldering Addendum (due to requests)</h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2">
    <tr>
      <td><img src="mbhp/cable_soldering1.jpg" width="320" height="250" border="0" alt="first cut the cable ends with a cutter"></td>
      <td class="TABCOLOR2">first cut the cable ends with a cutter</td>
    </tr>
    <tr>
      <td><img src="mbhp/cable_soldering2.jpg" width="320" height="250" border="0" alt="the cable ends should be tinned to ensure proper junctions"></td>
      <td class="TABCOLOR2">the cable ends should be tinned to ensure proper junctions</td>
    </tr>
    <tr>
      <td><img src="mbhp/cable_soldering3.jpg" width="320" height="250" border="0" alt="also the connectors should be tinned"></td>
      <td class="TABCOLOR2">also the connectors should be tinned</td>
    </tr>
    <tr>
      <td><img src="mbhp/cable_soldering4.jpg" width="320" height="250" border="0" alt="now you can solder the cables to the connectors very easily without additional tin"></td>
      <td class="TABCOLOR2"> now you can solder the cables to the connectors very easily without additional tin</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<!-- FOOTER -->
