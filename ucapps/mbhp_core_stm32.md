<!-- HEADER 3 MBHP_CORE_STM32 Module -->

# MIDIbox Hardware Platform, CORE_STM32 Module

<div><img src="mbhp/mbhp_core_stm32_v2.jpg" width="550" height="413"></div>

After 10 years of using the [PIC](mbhp_core.html) as microcontroller for the MIDIbox Hardware Platform, and living with all the limitations, I decided to switch to a modern 32bit controller in order to develop more powerful applications, and to give other programmers the possibility to realize their own ideas without the need for learning assembly language once performance or memory utilisation does matter.

**This module is [expired](mbhp_expired.html), as the successor [MBHP_CORE_LPC17](mbhp_core_lpc17.html) doesn't require SMD soldering and therefore is more DIY friendly!**

At 2008 while I evaluated different microcontrollers, it turned out, that <a href="http://www.st.com/stm32" target="_blank">STM32 by ST Microelectronics</a> was the ideal candidate for the MBHP due to following reasons:
- 512k Flash and 64k RAM gives enough freedom for future applications
- Almost the same price as for a PIC (ca. 10..15 EUR); it doesn't cost much money to upgrade multiple MIDIboxes
- Easily available for private persons in small quantities, e.g. at Mouser and Digikey
- ARM Cortex-M3 CPU is widely supported by the GNU toolchain, accordingly source code can be compiled under Windows/Linux/MacOS w/o spending money for an expensive ARM compiler
- Much better performance - compared to PIC or ATMega, the STM32 really plays in a different league because of the higher frequency (72 MHz), higher data width (32bit), hardware multiplier and division unit, etc.
- Very useful integrated peripherals for MIDI and Synthesizer applications, such as UART, SPI, I2C, USB, CAN, Timers, ADC, DAC
- It's easy to interface external components like [SD Card](mbhp_sdcard.html), I2S Audio DACs, [Ethernet Controller](mbhp_eth.html), etc.
- STM32 is supplied at 3.3V, but 5V tolerant inputs allow to access all existing MBHP modules without additional hardware. Even for output functions no level shifters are required when pins are used in Open Drain mode with external Pull-Up to 5V
- Performance boost by using the DMA for background operations, such as scanning DIN/DOUT modules, analog inputs but also I2S transfers (Audio Output) w/o loading the CPU
- Very helpful peripheral driver library provided by STM
- Supported by a free available Realtime Operating System: <a href="https://www.freertos.org" target="_blank">FreeRTOS</a>
- Supported by <a href="https://openocd.berlios.de/web/" target="_blank">OpenOCD</a> for flashing a virgin device and debugging via JTAG
- Fast upload of application code via USB MIDI (ca. 14..17kb/s) - thanks to the [MIOS32 Bootloader](mios32_bootstrap_newbies.html) no JTAG or COM programmer required for common users
- Due to improved performance, it allowed me to program MIOS32 and some first applications completely in C. This finally makes MIDIbox applications portable, e.g. it is possible to emulate a MIDIbox on a PC/Mac.

Ok, enough praises for this nice toy. Here a list of issues/imperfections I don't really like, but which have to be accepted as long as there are no better alternative solutions on the market (update: now [it is](mbhp_core_lpc17.html))
- Chip is only available in fine pitch SMD package, which is hard to solder, especially for Newbies (therefore STM32 presoldered boards will be provided)
- Embedded flash has to be accessed with two wait cycles, which slows down the CPU whenever code isn't already available in the prefetch buffer. This can lead to different timing behaviour of a routine depending on the address the linker located the code.
- USB and CAN interface cannot be used in parallel, since they share the same memory
- no ROM based USB Bootloader, so that the MIOS32 Bootloader can only be flashed via JTAG or RS232
- Pin mapping suboptimal in some cases. E.g., the two DAC outputs overlay SPI1 pins, which are used to access a SD card. SRIO chain has to use SPI1 instead of SPI2 if I2S based DAC should be connected, or JTAG pins have to be used for I2S, which limits the debugging capabilities
- ADCs cannot be supplied at 5V, 3.3V is the limit. This decreases the signal/noise ratio. The [MBHP_AINSER64](mbhp_ainser64.html) module helps to overcome this by using an external 5V ADC.
- DMA doesn't support decrement address function, so that SRIO (serial shift register input and output) streams have to be reversed by software.
- I2C peripheral has conceptional flaws which requires the usage of high priority interrupts to prevent corrupted transfers

**Please note:** in the year 2011 I evaluated current microcontroller solutions again and switched to LPC1769 since it offers more features for almost the same price - see also the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) page.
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
      <td class="TABCOLOR2"><i>MBHP_CORE_STM32_V2</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_stm32_v2.pdf">mbhp_core_stm32_v2.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_stm32_R1b.brd">mbhp_core_stm32_R1b.brd</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_stm32_R1b.png">mbhp_core_stm32_R1b.png</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_stm32_orderlist.txt">mbhp_core_stm32_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_stm32_midi3_extension.pdf">mbhp_core_stm32_midi3_extension.pdf</a></td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">Optional MIDI IN3/OUT3 extension for MBHP_CORE_STM32 module (must be explicitely enabled by firmware)</td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Available Ports </h2></dt>
   <dd>
<p class="DESC">Following interfaces are provided by the core module:
  <dd></dd></p><table class="BOX" width="100%" border="1" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Name</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>No. of pins</strong></span></td>
      <td nowrap class="TABCOLOR1"><span class="fs-small"><strong>Description</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J1</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Connection to a powersupply unit (PSU). A 7V-10V transformer, or a wall adapter could be used. At least 500 mA is recommended, especially if a backlit display is connected. AC or DC doesn't matter, since the rectifier behind J1 converts to DC anyhow. Also the polarity has not to be taken into account. </td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Alternatively the core module can be supplied via USB.<br>
In addition, this port gives you a "MIDI USB" and/or "Virtual COM" interface. Also protocols like "Mass Storage Device" to access a SD Card directly from a computer are possible, but unfortunately Windows XP and Vista don't allow to use the appr. drivers in parallel, Windows could even crash when the USB cable is connected, therefore only one protocol is activated by default.<br>However, parallel usage of multiple protocols works fine under MacOS and Linux when explicitely enabled in the MIOS32 configuration.<br>
Applications can be updated via USB port, it's the <a href="mios32_bootstrap_newbies.html">fastest option</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J17</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">This jumper enables power supply via USB. Before closing the jumper, ensure that any other supply sources (e.g. at J1 or J2) are removed to avoid shorts or backcurrents to your PC!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2"><b>When used as +5V output:</b> to supply modules which are not connected to a Jxx port which already provides a 5V output. Note that the 7805 gets very hot when it delivers currents above 500 mA. Maximum current drain is 1A!<br>
      <b>When used as +5V input: </b> for supplying the core from an external stabilized Power Supply Unit (PSU). The voltage regulator (IC3) doesn't need to be connected, also the rest of the voltage stabilization circuit between J1 and J2 (X1, C8, C9) can be left out. If the core module (and all connected modules to this branch) drains more than 100 mA, it's recommended to mount C8 directly to J2 (a small cable between the outer soldering pads of the left-out 7805 will do this).</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3</td>
      <td class="TABCOLOR2">20</td>
      <td class="TABCOLOR2">Standard 20 pin interface to JTAG Wiggler, see <a href="mios32_bootstrap_experts.html">this page</a> for details.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">IIC port. Interface to <a href="mbhp_bankstick.html">BankSticks</a> or to MBHP_IIC_* modules like <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5a/b/c</td>
      <td class="TABCOLOR2">3*10</td>
      <td class="TABCOLOR2">Analog sources (like pots) can be connected to this port (12 pots maximum). If more analog pins should be scanned, please use the <a href="mbhp_ainser64.html">MBHP_AINSER64</a> module! There are also some application which use this pin as digital in- or output (mostly described in README.txt file).</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J8/J9</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">SPI port <b>TODO</b>. J8 is the interface to the <a href="mbhp_dout.html">DOUT module</a> chain, whereas J9 is the interface to the <a href="mbhp_din.html">DIN module</a> chain.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J11</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">This port provides two MIDI IOs at TTL level, interface to the <a href="mbhp_ltc.html">LED/Thru/COM module</a>. Can also be used to cascade multiple core modules in a MIDI chain (see <a href="midibox_link.html">MIDIbox Link</a>). <b>Note:</b> It's possible to distribute the Tx (MIDI Out) signal to multiple cores, but it isn't allowed to connect more than one Tx output to a Rx input. Instead, a <a href="midimerger.html">MIDImerger</a> is necessary to combine multiple MIDI IN sources.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J12/J20</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">MIDI OUT port 1 and 2. See the schematic, how to connect a MIDI socket to this port.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J13/J21</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">MIDI IN port 1 and 2. See the schematic, how to connect a MIDI socket to this port.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J15a/b</td>
      <td class="TABCOLOR2">16</td>
      <td class="TABCOLOR2">Interface to one or two <a href="mbhp_lcd.html">LC display module(s)</a>.<br>
Please note that the pinout is different compared to the <a href="mbhp_core.html">MBHP_CORE</a> module!
<b>TODO</b></td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J16</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">SPI Interface to <a href="mbhp_sdcard.html">SD Card</a> and SPI based Ethernet Interface like <a href="mbhp_eth.html">MBHP_ETC</a>.<br>
Such modules can be easily connected with a single 10-wire ribbon cable and 3 IDC connectors as shown in <a href="mbhp/mbhp_eth_sdcard_combined.jpg">this picture</a>.<br>
      <b>Important:</b> The resistor array R30 shouldn't be connected when a SD Card or ENC28J60 (Ethernet Chip) is used, because pads are configured in Push-Pull mode at 3.3V.<br>
       SD Card transfers could work unstable with these Pull-Up resistors!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J18</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">CAN interface at TTL level as used by <a href="midibox_network.html">MBNet</a>.<br>
Please note, that STM32 doesn't allow to use CAN and USB at the same time, since these peripherals share the same memory.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J19</td>
      <td class="TABCOLOR2">8</td>
      <td class="TABCOLOR2">Interface to application specific module extensions like the <a href="mbhp_ainser64.html">AINSER64</a> and <a href="mbhp_aout.html">AOUT</a> module. Prepared for serial interfaces (although not driven by an integrated SPI), two chip select lines are available, additional select lines can be taken from free pins.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J23/J27</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Boot mode jumpers. See schematic for the 4 available options.<br>
The application is started when these jumpers are <b>NOT</b> connected!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J24/J25/J26</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">5V/3.3V supply options for serial ports <b>TODO</b></td>
    </tr>
  </table></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide </h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2">
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_2.jpg" width="280" height="246" border="0" alt="This is the minimum number of components to get a sign of life from a preburned STM32 chip which already contains the MIOS32..."></td>
      <td class="TABCOLOR2">This is the minimum number of components to get a sign of life from a preburned STM32 chip which already contains the <a href="mios32_bootstrap_newbies.html">MIOS32 bootloader</a>:
<ul class="CL">
<li>the USB socket (to supply 5V from a USB port)
</li><li>Jumper J17 to connect USB power lines to the 5V rail
</li><li>3.3V voltage regulator IC7
</li><li>100nF/100uF bypass caps C12 and C13
</li><li>10k Resistor Array R2a-d
</li><li>Status LED and 470 ohm resistor R15
</li></ul>
Note that J3 socket is only required if you burn the bootloader via JTAG by yourself.
      </td>
    </tr>
    <tr>
      <td class="TABCOLOR2" colspan="2">Once you plug the USB cable into the socket, the LED will flash three times with a slow PWM modulation. This is because the chip is clocked by the internal HSI oscillator at 8 MHz only.<br>
USB transfers are not possible at this low frequency!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_3.jpg" width="280" height="206" border="0" alt="Disconnect the USB cable, and add the 12 MHz crystal and the two 33 pF caps C1/C2."></td>
      <td class="TABCOLOR2">Disconnect the USB cable, and add the 12 MHz crystal and the two 33 pF caps C1/C2.<br>
Once the chip is powered again, the LED will flash much faster with a period of 1 second.<br>
It will only flash three times, thereafter the (default test) application is started. It's up to the application how the on-board LED is used thereafter.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_4.jpg" width="280" height="237" border="0" alt="Disconnect the USB cable, and add the two 27 Ohm resistors R9 and R10 the 1k pull-up resistor R14 Connect the USB cable..."></td>
      <td class="TABCOLOR2">Disconnect the USB cable, and add 
<ul class="CL">
<li>the two 27 Ohm resistors R9 and R10
</li><li>the 1k pull-up resistor R14
</li></ul>
Connect the USB cable again.<br>
After two seconds (LED stopped flashing) your OS should report a new MIDI port.
      </td>
    </tr>
    <tr>
      <td class="TABCOLOR2" colspan="2">Open MIOS Studio, enable the MIOS32 option, push the Query button as described in the <a href="mios32_bootstrap_newbies.html">Bootloader page</a> - you should get some informations about the chip and the running application.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_5.jpg" width="280" height="189" border="0" alt="Disconnect the USB cable, and add the 100 nF bypass caps C3, C4, C5, C6, C7, C16 the 10 uF cap C17 the 100k resistor R1 41k..."></td>
      <td class="TABCOLOR2">Disconnect the USB cable, and add
<ul class="CL">
<li>the 100 nF bypass caps C3, C4, C5, C6, C7, C16
</li><li>the 10 uF cap C17
</li><li>the 100k resistor R1
</li><li>4*1k resistor array R33
</li><li>Jumper J27
</li></ul>
      </td>
    </tr>
    <tr>
      <td class="TABCOLOR2" colspan="2">Close Jumper J27 to test the Bootloader Hold function. The application won't be started, instead the USB port will be available immediately so that you can upload code for the case that the application crashed and doesn't enable USB anymore.<br>
The LED will flicker 7 times in this mode, and thereafter stays on. Whenever a new MIOS32 SysEx code block or query is received, the LED will flash 7 times again.<br>
Remove the jumper to start the application.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_6.jpg" width="280" height="193" border="0" alt="Add Jumper J23 (Boot0) and MIDI Link port J11 to the board."></td>
      <td class="TABCOLOR2">Add 
<ul class="CL">
  <li>Jumper J23 (Boot0)
  </li><li>and MIDI Link port J11 to the board.
</li></ul>
<b>You will never need to close J23 as long as you don't use the ROM based RS232 bootloader.</b><br>
Accordingly, following advice is only relevant for the case that you neither own a preprogrammed STM32, nor a JTAG programmer: you are not able to test the MIOS32 bootloader as long as it hasn't been flashed into the chip. Now you have the minimal infrastructure to do this as described on the <a href="mios32_bootstrap_experts.html">Experts page</a>.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_7.jpg" width="280" height="189" border="0" alt="Let's stuff the MIDI interface circuit: 220 Ohm Resistors R20, R21, R22, R25, R26, R27 1k Resistors R18, R23 4k7 Resistors..."></td>
      <td class="TABCOLOR2">Let's stuff the MIDI interface circuit:
<ul class="CL">
  <li> 220 Ohm Resistors R20, R21, R22, R25, R26, R27
  </li><li> 1k Resistors R18, R23
  </li><li> 4k7 Resistors R19, R24
  </li><li> 1N4148 Diodes D2, D3
  </li><li> two 8 pin IC sockets and 6N138 Optocouplers IC4, IC5
  </li><li> four PCB MIDI sockets, or optionally J12/J13/J20/J21 headers to external MIDI sockets (mounted on the rear side of your MIDIbox)
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_io_test_query.gif" width="280" border="0" alt="Check each MIDI In/Out port by connecting it via a common MIDI interface to your computer, opening MIOS Studio, selecting..."></td>
      <td class="TABCOLOR2">Check each MIDI In/Out port by connecting it via a common MIDI interface to your computer, opening MIOS Studio, selecting the correct MIDI interface, and using the "Query" button. If the core responds with some informative messages, the bidirectional communication is working.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_8.jpg" width="280" height="210" border="0" alt="The LCD interface: 16 pin socket and 74HC595 (IC2) BC337 Transistor T1 100 nF cap C14 two 10k Trimmpots P1, P2 10k Resistor..."></td>
      <td class="TABCOLOR2">The LCD interface:
<ul class="CL">
  <li> 16 pin socket and 74HC595 (IC2)
  </li><li> BC337 Transistor T1
  </li><li> 100 nF cap C14
  </li><li> two 10k Trimmpots P1, P2
  </li><li> 10k Resistor R12 and 1k Resistor R13
  </li><li> two 2x8 DIL headers
</li></ul>
Note that the second LCD (connected to J15B) is only supported by a small number of applications - like MIDIbox SEQ V4. It won't be initialized by default!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_9.jpg" width="280" height="210" border="0" alt="Serial ports consist of: 2x5 DIL headers J8/9, J16 and J19 Pull-Up resistors arrays R30, R32 (41k arrays) and R31 (4220 Ohm..."></td>
      <td class="TABCOLOR2">Serial ports consist of:
<ul class="CL">
  <li> 2x5 DIL headers J8/9, J16 and J19
  </li><li> Pull-Up resistors arrays R30, R32 (4*1k arrays) and R31 (4*220 Ohm array) - note that they only have to be stuffed in special cases (see below)
  </li><li> 3.3V/5V selection jumpers J24, J25, J26
</li></ul>
Pull-Up resistors are only required if a 5V supplied module is connected to a serial port. This is mostly the case for J8/J9, where the SRIO chain is connected by default. It's not required for a SD Card, which is supplied at 3.3V and usually connected to J16.<br>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_10.jpg" width="280" height="222" border="0" alt="For J8/J9 (R31) it is recommended to use 220 Ohm resistors, especially if many DIN/DOUT modules are connected."></td>
      <td class="TABCOLOR2">For J8/J9 (R31) it is recommended to use 220 Ohm resistors, especially if many DIN/DOUT modules are connected. For other ports 4*1k arrays are sufficient and recommended as long as the 5V option is used (again: leave out the array if 3.3V option is used!).<br>
If you are planning to use the core module for different applications, you can use SIP socket strips for the 3 resistor arrays, so that you are able to remove/replace them whenever required. The 5 pins of the arrays can be extended with cutted resistor legs (yeah - here we need them again)<br>
TODO: provide table with all the options
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_11.jpg" width="280" height="210" border="0" alt="Add the components for the remaining ports: 2x5 DIL headers for J5A/B/C 2 pin header J18, 1k resistor R11, 1N4148 diode for..."></td>
      <td class="TABCOLOR2">Add the components for the remaining ports:
<ul class="CL">
  <li>2x5 DIL headers for J5A/B/C
  </li><li>2 pin header J18, 1k resistor R11, 1N4148 diode for CAN
  </li><li>4 pin header J4 and two 2k2 resistors R7/R8 for IIC
      </li></ul></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_12.jpg" width="280" height="228" border="0" alt="Finally add the 7805 based voltage regulation unit if the core shouldn't be supplied via USB, but by an external PSU or..."></td>
      <td class="TABCOLOR2">Finally add the 7805 based voltage regulation unit if the core shouldn't be supplied via USB, but by an external PSU or transformer:
<ul class="CL">
  <li>2200 uF cap C8, 330 nF cap C9
  </li><li>47 uF cap C10, 100 nF cap C11
  </li><li>7805 voltage regulator IC6
  </li><li>Bridge Rectifier X1
  </li><li>AC or DC input J1
  </li><li>5V input or output J2
</li></ul>
Note that USB Power Jumper J17 <b>has to be removed</b> when the core is supplied externally!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32_v2.jpg" width="280" height="210" border="0" alt="DONE! :-)"></td>
      <td class="TABCOLOR2"><b>DONE! :-)</b>
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Special Guide: SMD Soldering</h2></dt>
  <dd>
  <p class="INFO">This part is directed to people who want to solder the STM32 chip by themself.<br>
You shouldn't try this if you haven't soldered SMD parts before. I recommended to start with a smaller project like <a href="mbhp_usb_gm5.html">MBHP_USB_GM5</a> to gain your soldering experiences! Especially to ensure that you won't burn 10..20 EUR just because you thought that you could master this job immediately to save money.<br>
In fact, the required equipment is more expensive than buying a board with preasoldered STM32.</p>
<p class="DESC">Presoldered and bootstrapped chips will be available in <a href="http://www.avishowtech.com/mbhp" target="_blank">SmashTV's shop</a> soon!</p>
<p class="DESC">Continue at the great surface mount soldering video at <a href="http://curiousinventor.com/guides/Surface_Mount_Soldering/101" target="_clean">curiousinventor.com</a>.</p>
  </dd>
</dl>

<dl>
  <dt><h2>  Special Guide: Connecting a 2x40 (or 2x20) LCD</h2></dt>
  <dd>
  <p class="INFO">The pinning of the 2x8 LCD connectors J15A and J15B is mirrored to simplify the cabling of common 2x40 displays (and partly due to historical reasons - it's originated from the so called "UltraPCB").<br>
Following pictures illustrate the orientation of the IDC connectors:
</p><p></p><div><img src="mbhp/mbhp_core_stm32_lcd_cable1.jpg" width="550" height="344"></div>
<p></p><div><img src="mbhp/mbhp_core_stm32_lcd_cable2.jpg" width="550" height="317"></div>
  </dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">A big thank-you goes to nILS for creating the layout, Bugfight and especially StrydOne and This for MIOS32 beta testing, Seppoman for providing the first STM32 presoldered prototype boards to programmers, SmashTV for providing STM32 presoldered PCBs to users, and to everybody else who gave me helpful proposals and mental support.</p><p>
  </p></dd>
</dl>

<!-- FOOTER -->
