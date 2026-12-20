<!-- HEADER 3 MBHP_CORE_LPC17 Module -->

# MIDIbox Hardware Platform, CORE_LPC17 Module

<div><img src="mbhp/mbhp_core_lpc17_v1.jpg" width="550" height="283"></div>

MBHP_CORE_LPC17 is the successor of the [MBHP_CORE_STM32](mbhp_core_stm32.html) module, and an alternative solution to the [MBHP_CORE_STM32F4](mbhp_core_stm32f4.html) module.

Main features of the <a href="https://www.nxp.com" target="_blank">NXP LPC1769</a> based MBHP_CORE_LPC17 module:
- 512k Flash and 64k RAM like [MBHP_CORE_STM32](mbhp_core_stm32.html)
- The prebuilt LPCXPRESSO is available for 20 EUR at <a href="https://www.embeddedartists.com/products/lpcxpresso/lpc1769_xpr.php" target="_blank">Embedded Artists</a> (+ VAT + shipping - in total ca. 30 EUR with "First Class Mail" option). **News:** now also available directly in Germany for 24 EUR + Shipping from <a href="https://www.watterott.com/de/LPC1769-LPCXpresso-Board" target="_blank">Watterott</a>, in France from <a href="https://www.lextronic.fr/P19864-module-lpc1769-lpcxpresso-board.html" target="_blank">Lextronic</a>, and in the USA from <a href="https://www2.mouser.com/ProductDetail/Embedded-Artists/EA-XPR-003/?qs=S92LKl1JvFyxqKp2Q1rskQ%3d%3d" target="_blank">Mouser (#924-EA-XPR-003)</a>!\
  It will just be attached to the MBHP_CORE_LPC17 PCB
- Easily available for private persons in small quantities and no SMD soldering skills required
- ARM Cortex-M3 CPU is widely supported by the GNU toolchain, accordingly source code can be compiled under Windows/Linux/MacOS w/o spending money for an expensive ARM compiler
- Much better performance - compared to PIC or ATMega, the LPC17xx really plays in a different league because of the higher frequency (120 MHz), higher data width (32bit), hardware multiplier and division unit, etc.
- MIOS32 applications are typically running ca. 30..50% faster than on STM32F103RE @ 72 MHz
- Very useful integrated peripherals for MIDI and Synthesizer applications, such as UART, SPI, I2C, USB, CAN, Timers, ADC, DAC, Ethernet
- in distance to STM32F103RE, CAN and USB can be used in parallel
- the integrated ethernet interface leads to ca. 3 times higher throughput compared to the [MBHP_ETH](mbhp_eth.html) based solution. Performance could even be better by improving the uIP driver.
- It's easy to interface external components like [SD Card](mbhp_sdcard.html) and I2S Audio DACs
- LPC17xx is supplied at 3.3V, but 5V tolerant inputs allow to access all existing MBHP modules without additional hardware.
- Performance boost by using the DMA for background operations, such as scanning DIN/DOUT modules, analog inputs but also I2S transfers (Audio Output) w/o loading the CPU
- Supported by a free available Realtime Operating System: <a href="https://www.freertos.org" target="_blank">FreeRTOS</a>
- no programmer for flash required, LPC-Link is part of the LPCXPRESSO board to program the MIOS32 bootloader into a "virgin" device
- Fast upload of application code via USB MIDI (ca. 20..40kb/s) - thanks to the [MIOS32 Bootloader](mios32_bootstrap_newbies.html)
- Due to improved performance, it allowed me to program MIOS32 and some first applications completely in C. This finally makes MIDIbox applications portable, e.g. it is possible to emulate a MIDIbox on a PC/Mac.

Ok, enough praises for this nice toy. Here a list of issues/imperfections that I don't really like:
- ADCs cannot be supplied at 5V, 3.3V is the limit. This decreases the signal/noise ratio. The [MBHP_AINSER64](mbhp_ainser64.html) and [MBHP_AINSER8](mbhp_ainser8.html) module helps to overcome this by using an external 5V ADC.
- all DMA channels share a single interrupt. Request flags have to be checked by the interrupt handler, this consumes some cycles (however, the high CPU frequency somehow compensates this drawback)
- DMA doesn't support decrement address function, so that SRIO (serial shift register input and output) streams have to be reversed by software.
- output pins can't be used in open drain mode if a peripheral function like SPI or UART is assigned to it. This seems to be a design bug, because it isn't mentioned in the user manual (in distance: the description of the IO configuration implies that it should work, but it doesn't) - NXP support contacted, no reply yet!
- accordingly, such peripheral output functions can't be pulled to 5V, 74HCL based buffers are required (part of MBHP_CORE_LPC17 module).
- this limitation especially hurts for the MIDI OUTs, which can't be supplied at the (commonly used) 5V anymore. As a counter measure, R21, R22, R26 and R27 resistors are 47 Ohm instead of 220 Ohm to achieve a current of more than 5 mA for driving the optocoupler of the MIDI target device.
- RTC can only be clocked at 1 Hz by an external 32kHz crystal. Accordingly it isn't possible to use it at mS accuracy (no possibility to clock it by the main oscillator)
- RAM splitted into two 32k halves, there is a gap between the two SRAM ranges which makes it difficult for a code developer to locate variables in GCC. This will lead to unwanted dependencies for bigger MIOS32 applications (large arrays have to be assigned to RAM sections in the C code)

However, although some of these limitations are really annoying, I find the LPC17xx family a good alternative to [STM32F4](mbhp_core_stm32f4.html) for the MIDIbox Hardware Platform, especially due to the inexpensive LPCXPRESSO boards with on-board Ethernet PHY.

<!-- TOC -->

<dl>
  <dt><h2>  Installing the MIOS32 Bootloader </h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2" width="640">
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_program6.jpg" width="280" border="0" alt="The original LPCXpresso board consists of a debug interface (left side) and the so called target (right side), which we will..."></td>
      <td class="TABCOLOR2">The original LPCXpresso board consists of a debug interface (left side) and the so called target (right side), which we will attach on the MBHP_CORE_LPC17 module later.<br>
      Before a MIOS32 application can be uploaded via USB-MIDI, it's required to install the MIOS32 Bootloader. This can be done with the freely available LPCXpresso IDE.
    </td></tr>
    <tr>
      <td class="TABCOLOR2" colspan="2">Please note that the IDE got changes in the last months which make it more difficult to upload the precompiled binary as described below.<br>
      Therefore it's recommended to <a href="http://www.lpcware.com/lpcxpresso/downloads/older" target="_blank">download version 5.2.6</a> from the <a href="http://lpcxpresso.code-red-tech.com" target="_blank">Code Red Technologies</a> webpage.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_program5.jpg" width="280" border="0" alt="Note that a registration is required to get access to the IDE installation package."></td>
      <td class="TABCOLOR2">Note that a registration is required to get access to the IDE installation package. A version for Windows and Linux is available. Mac Users can run the Windows or Linux version on a virtual machine like <a href="https://www.virtualbox.org" target="_blank">VirtualBox</a> (this is what I did - both variants are working fine!).<br>Once the IDE has been installed, another registration has to be done to enable the LPC-Link interface - ready!
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_lpc17_program_win2.png"><img src="mbhp/mbhp_core_lpc17_program_win2.png" width="280" border="0" alt="After the LPCxpresso IDE has been opened, create a new &quot;FreeRTOS project&quot; for LPC1700 controllers."></a></td>
      <td class="TABCOLOR2">After the LPCxpresso IDE has been opened, create a new "FreeRTOS project" for LPC1700 controllers.<br>This project is only used as a dummy to enable the flash programmer - you don't need to change something in the code template, it won't run under MIOS32 anyhow!<br>(You will transfer a precompiled binary into the flash)
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_lpc17_program_win3.png"><img src="mbhp/mbhp_core_lpc17_program_win3.png" width="280" border="0" alt="Select the LPC1769 target."></a></td>
      <td class="TABCOLOR2">Select the LPC1769 target. It's red marked because it isn't fully supported by the evaluation version of this IDE - but again: for application development you wouldn't use this IDE anyhow!
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_lpc17_program_win4.png"><img src="mbhp/mbhp_core_lpc17_program_win4.png" width="280" border="0" alt="Click on the small &quot;Program Flash&quot; icon"></a></td>
      <td class="TABCOLOR2">Click on the small "Program Flash" icon
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_lpc17_program_win5.png"><img src="mbhp/mbhp_core_lpc17_program_win5.png" width="280" border="0" alt="Click on the &quot;Browse&quot; button and search for the project.bin binary of the MBHP_CORE_LPC1769 directory which comes..."></a></td>
      <td class="TABCOLOR2">Click on the "Browse" button and search for the project.bin binary of the MBHP_CORE_LPC1769 directory which comes with the <a href="mios32_download.html">MIOS32 Bootloader</a> application. Note that you've to explicitely change the file search mask to "*.bin", since this isn't done by default (-&gt; project.bin file not displayed)
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_lpc17_program_win6.png"><img src="mbhp/mbhp_core_lpc17_program_win6.png" width="280" border="0" alt="Click on the &quot;OK&quot; button to program the bootloader into the flash."></a></td>
      <td class="TABCOLOR2">Click on the "OK" button to program the bootloader into the flash.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_program7.jpg" width="280" border="0" alt="Finally disconnect the USB plug, connect it again."></td>
      <td class="TABCOLOR2"><b>Finally disconnect the USB plug, connect it again.</b><br>
    The red status LED should slowly fade three times (effect via PWM modulation) - the MIOS32 bootloader is up and running!
      </td>
    </tr>
    <tr>
      <td class="TABCOLOR2" colspan="2">
        Please note that the bootloader doesn't work through the USB port of LPC-Link! Instead, a second USB socket will be required, which is directly connected to the LPC1769 target, and which is part of the MBHP_CORE_LPC17 module. But before we can use it, some additional preparations are required as explained in the next sections.
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Preparing the LPCXpresso module </h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2" width="640">
    <tr>
      <td class="TABCOLOR2" colspan="2">
        The next step is <b>optional!!!</b> and only recommended for <b>experienced DIYers</b>.<br>
        We will split the LPCXpresso module into two pieces for aesthetical reasons. Once this has been done, the LPC-Link can still be connected to the target via headers, or optionally a standard JTAG interface could be connected via J3 of the MBHP_CORE_LPC17 module to allow access via alternative debug software (and to overcome the 128k limit for debugging purposes).
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare1.jpg" width="280" border="0" alt="Several methods can be found on the web, here I propose an alternative solution."></td>
      <td class="TABCOLOR2">Several methods can be found on the web, here I propose an alternative solution. You need a veroboard, a 1-row SIL header with 8 pins, and a so called Stanley knife (carpet knife, german "Teppichmesser").
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare2.jpg" width="280" border="0" alt="Stick the SIL header at the border of the vero board; no soldering required (because you want to re-use the SIL header later..."></td>
      <td class="TABCOLOR2">Stick the SIL header at the border of the vero board; no soldering required (because you want to re-use the SIL header later for other purposes).
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare3.jpg" width="280" border="0" alt="Now stick the other side of the SIL header into J4 of the target board - again: no soldering required!"></td>
      <td class="TABCOLOR2">Now stick the other side of the SIL header into J4 of the target board - again: no soldering required!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare4.jpg" width="280" border="0" alt="Now you have to cut a deep groove between the two PCB halves."></td>
      <td class="TABCOLOR2">Now you have to cut a deep groove between the two PCB halves. The veroboard will perfectly guide the knife. The PCB material is quite robust, so that it will require multiple (and especially strong!) cuts. The first time it took me more than 10 minutes to get a sufficient groove, the next time (with some practice and less patience) maybe two minutes.
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare5.jpg" width="280" border="0" alt="Now you can gently try to separate the boards."></td>
      <td class="TABCOLOR2">Now you can gently try to separate the boards. Continue with the previous step if it doesn't work - period!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare6.jpg" width="280" border="0" alt="Finally separated."></td>
      <td class="TABCOLOR2">Finally separated. The sharp ends could be beveled with a file!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare7.jpg" width="280" border="0" alt="Now add male headers at the bottom of the target board."></td>
      <td class="TABCOLOR2">Now add male headers at the bottom of the target board. You will need:
        <ul class="CL">
          <li>two 27-pin SIL headers for the upper/lower side
          </li><li>one 2x6-pin DIL header and a 6-pin SIL header for the right side (pin 19 not used, no need to add a header there)
          </li><li>Please note, that some people might prefer to solder female sockets instead - see also the "Making the LPCXPRESSO module removable" topic below!
        </li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare8.jpg" width="280" border="0" alt="A 8-pin SIL header should be soldered at he bottom of the left side if a standard JTAG debugger will be connected via J3 of..."></td>
      <td class="TABCOLOR2">A 8-pin SIL header should be soldered at he bottom of the left side if a standard JTAG debugger will be connected via J3 of the MBHP_CORE_LPC17 module.<br>
If you are planning to use the LPC-Link instead, the 8-pin SIL header should be mounted at the top...
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_prepare9.jpg" width="280" border="0" alt="...so that it can be attached via a SIL female header like shown in this picture."></td>
      <td class="TABCOLOR2">...so that it can be attached via a SIL female header like shown in this picture.
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  IMPORTANT: Preparations if LPC-Link not separated</h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2" width="640">
    <tr>
      <td class="TABCOLOR2" colspan="2">
        If you decided not to separate the LPC-Link from the LPCXpresso module, it's mandatory to cut the 3.3V line from the two parts!<br>
        <b>As long as the 3.3V is connected to the LPCXpresso, the core module won't boot!!!</b>
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_lpc17_prepare_withlink.jpg"><img src="mbhp/mbhp_core_lpc17_prepare_withlink.jpg" width="280" border="0" alt="You could use a knife or a screwdriver to do this."></a></td>
      <td class="TABCOLOR2">You could use a knife or a screwdriver to do this. Note that the 8-pin SIL header and the JTAG socket don't have to be stuffed as well if the LPC-Link is available. On the other hand you don't need to remove them to get the core module working!<br>
      (click on picture to enlarge)
      </td>
    </tr>
    <tr>
      <td class="TABCOLOR2" colspan="2">
      Background: the 3.3V line between LPC-Link and target powers the core if an USB cable is connected to the LPC-Link module.<br>
      But usually we want to power the core from the USB socket of the MBHP_CORE_LPC17 module. As long as the 3.3V connection is available, the LPC-Link will be powered as well, and it forces the LPC1769 chip into reset as long as no debugger connection has been opened by the LPCXpresso IDE.<br>
      Once the MIOS32 Bootloader has been programmed, you don't need to use this IDE anymore to program an application, therefore the 3.3V connection can be safely removed.
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
   <dt><h2>  Download </h2></dt>
   <dd>
   <dd><table width="100%" border="0" cellspacing="5" cellpadding="0">
    <tr>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Module</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Schematic</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Layout Data</strong></span></td>
      <td class="TABCOLOR1"><span class="fs-small"><strong>Quick-view</strong></span></td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><i>MBHP_CORE_LPC17_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_lpc17.pdf">mbhp_core_lpc17.pdf</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_lpc17_pcb_v1_0.zip">mbhp_core_lpc17_pcb_v1_0.zip</a></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_lpc17_pcb_v1_0.png">mbhp_core_lpc17_pcb_v1_0.png</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_lpc17_orderlist.txt">mbhp_core_lpc17_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_lpc17_midi3_midi4_extension.pdf">mbhp_core_lpc17_midi3_midi4_extension.pdf</a></td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">Optional MIDI IN3/OUT3 and MIDI IN4/OUT4 extension for MBHP_CORE_LPC17 module (must be explicitely enabled by firmware)</td>
    </tr>
    <tr>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_lpc17_output_buffers.pdf">mbhp_core_lpc17_output_buffers.pdf</a></td>
      <td class="TABCOLOR2">10k</td>
      <td class="TABCOLOR2">Optional 3.3V-&gt;5V level shifters at various IO pins</td>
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
      <td class="TABCOLOR2">Optional connection to a powersupply unit (PSU). A 7V-10V transformer, or a wall adapter could be used. At least 500 mA is recommended, especially if a backlit display is connected. AC or DC doesn't matter, since the rectifier behind J1 converts to DC anyhow. Also the polarity has not to be taken into account.<br>
       Note that the prefered solution is to power the module via the USB socket (see below) - in fact J1 only exists due to historical reasons.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J22</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">Alternatively the core module can be supplied via USB (prefered solution).<br>
Once multiple LEDs and/or backlit LCDs are connected to the core module, it's recommended to use a "selfpowered" USB Hub like <a href="https://www.reichelt.de/USB-Hubs/MAXXTRO-MX-UAP/index.html?;ACTION=3;LA=444;GROUP=EU3;GROUPID=4831;ARTICLE=99781;START=0;SORT=artnr;OFFSET=16;SID=11TVLbZ38AAAIAAG9MIgIec1e46ae3eb4fc2fe4e011f269170227" target="_blank">this one from Reichelt</a>. Advantage: it has a power-switch!<br>
Using a hub has another advantage: it can be used to power multiple core modules even when no PC is available - this saves you from buying dedicated PSUs (therefore powering via J1 is obsolete).<br>
The USB port provides the "MIDI USB" protocol by default, which works more than 50..100 times faster than a common MIDI IN/OUT connection. Also protocols like "Mass Storage Device" (MSD) to access a SD Card directly from a computer are provided by most MIOS32 based firmwares.<br>
Applications can be updated quickly via USB port as <a href="mios32_bootstrap_newbies.html">explained here</a>.</td>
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
      <b>When used as +5V input: </b> for supplying the core from an external stabilized Power Supply Unit (PSU). The voltage regulator (IC6) doesn't need to be connected, also the rest of the voltage stabilization circuit between J1 and J2 (X1, C8, C9) can be left out. If the core module (and all connected modules to this branch) drains more than 100 mA, it's recommended to mount C8 directly to J2 (a small cable between the outer soldering pads of the left-out 7805 will do this).</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J3</td>
      <td class="TABCOLOR2">20</td>
      <td class="TABCOLOR2">Standard 20 pin interface to JTAG Wiggler, see <a href="mios32_bootstrap_experts.html">this page</a> for details.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4A</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">IIC port. Interface to <a href="mbhp_bankstick.html">BankSticks</a> or to MBHP_IIC_* modules like <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4B</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">A second IIC port, which can also be used as an additional MIDI IN/OUT port (MIDI IN4/OUT4) if enabled in MIOS32 (add "#define MIOS32_UART_NUM 4" to the mios32_config.h file).<br>
MIDI IN4 will be available on the J4B.SC. If a 6N138 based optocoupler circuit should be connected, replace the 2.2k pull-up R10 by 1k, or add a second 2.2k in parallel to get 1.1k effectively.<br>
MIDI OUT4 will be available on the J4B.SD pin, it isn't required to remove R9 if already soldered - it doesn't hurt.
</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5a/b</td>
      <td class="TABCOLOR2">2*10</td>
      <td class="TABCOLOR2">Analog sources (like pots) can be connected to this port (8 pots maximum). If more analog pins should be scanned, please use the <a href="mbhp_ainser64.html">MBHP_AINSER64</a> module! There are also some application which use this pin as digital in- or output (mostly described in README.txt file).<br>
Alternatively J5 pins can also be used as digital input and/or output pins (MIOS32_BOARD_J5_*, see tutorial applications).
And J5B.A6 (MIDI IN3) and J5B.A7 (MIDI OUT3) provide an alternative MIDI IO port as well if "#define MIOS32_UART_NUM 3" has been added to the mios32_config.h file (defines the number of UART ports).<br>
Sidenote: if MIDI IN4/OUT4 should be enabled, but J5B.A6/A7 should be used for other purposes - e.g. as pot inputs - just write "#define MIOS32_UART_NUM 4" and add "#define MIOS32_UART2_ASSIGNMENT 0" to the mios32_config.h file.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J8/J9</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">DMA driven SPI port which works at 5V level. J8 is the interface to the <a href="mbhp_dout.html">DOUT module</a> chain, whereas J9 is the interface to the <a href="mbhp_din.html">DIN module</a> chain.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J11</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">NOT PART OF THE MBHP_CORE_LPC17 PCB DUE TO SPACE REASONS!<br>
      This port provides two MIDI IOs at TTL level, interface to the <a href="mbhp_ltc.html">LED/Thru/COM module</a>. Can also be used to cascade multiple core modules in a MIDI chain (see <a href="midibox_link.html">MIDIbox Link</a>). <b>Note:</b> It's possible to distribute the Tx (MIDI Out) signal to multiple cores, but it isn't allowed to connect more than one Tx output to a Rx input. Instead, a <a href="midimerger.html">MIDImerger</a> is necessary to combine multiple MIDI IN sources.</td>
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
Please note that the pinout is different compared to the <a href="mbhp_core.html">MBHP_CORE</a> module!<br>
See also special section at the end of this page!
</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J15_S</td>
      <td class="TABCOLOR2">3</td>
      <td class="TABCOLOR2">Allows to select between 5V and 3.3V based LCDs.<br>
      For common LCDs (5V based) please stuff the jumper between the middle and 5V pin - the LCD won't be supplied (= won't work) without this jumper!
</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J16</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">DMA driven SPI port at 3.3V level for <a href="mbhp_sdcard.html">SD Card</a> and additional fast serial interfaces in future. Two chip select lines are available, additional chip selects could be provided by other free pins.<br>
See the <a href="mbhp_sdcard.html">MBHP_SDCARD</a> page for cheap SD Card adapters.
</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J18</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">CAN interface at TTL level as used by <a href="midibox_network.html">MBNet</a>.<br>
This port can also be used for measuring frequencies as demonstrated in <a href="https://github.com/midibox/mios32/tree/master/apps/examples/cv_autotune" target="_blank">this example</a>.
</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J19</td>
      <td class="TABCOLOR2">8</td>
      <td class="TABCOLOR2">Interface to application specific module extensions at 5V level like the <a href="mbhp_ainser64.html">AINSER64</a> and <a href="mbhp_aout.html">AOUT</a> module. Prepared for serial interfaces (although not driven by an integrated SPI), two chip select lines are available, additional select lines can be taken from free pins.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J27</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">Bootloader HOLD Mode jumper. The application will be started when this jumper is <b>NOT</b> connected! Bootloader entry will be forced with connected jumper (fallback solution if the application crashes during initialisation).</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J28</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">I2S (Audio DAC) Interface as documented at the <a href="mbhp_i2s.html">MBHP_I2S</a> page. Can also be used as general purpose IO port with 4 IO pins by using the MIOS32_BOARD_J28* functions.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J10</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">General purpose IO port with 8 pins, accessible via MIOS32_BOARD_J10* functions. Mostly used for the "Standard Control Surface" (SCS, see the appr. tutorial application and <a href="mbhp/mbhp_scs_for_j10.pdf">this schematic</a>) to connect buttons and encoders without the need for a DIN Shift Register.</td>
    </tr>
  </table></dd>
</dl>

<dl>
  <dt><h2>  Minimal Circuit to get USB running</h2></dt>
  <dd>
      <p class="DESC">Following minimal circuit is helpful for impatient builders who want to do some experiments with the LPCXPRESSO running under MIOS32 without using the complete MBHP_CORE_LPC17 module. Interaction with the application is possible via the MIOS Studio Terminal and via MIDI of course!</p>
      <p class="DESC">It provides:
        </p><ul class="CL">
          <li>USB Socket for USB-MIDI and to connect to <a href="mios_studio.html">MIOS Studio</a>
          </li><li>jumper for disconnecting the USB power supply
          </li><li>3.3V voltage regulator LF33, 100 uF and 100 nF caps
          </li><li>an optional Bootloader Hold jumper which could be useful if the application hangs up due to a programming error (if this happens: close this jumper and reconnect the On/Off jumper to reboot the core - the bootloader stays active and a new .hex file can be uploaded).<br>
          Note that code upload is possible w/o this HOLD jumper if the application is working properly. In other words: the jumper is only a fallback solution for developers.
        </li></ul>
      <p class="DESC">Other components such as MIDI IN/OUT sockets, MagJack for Ethernet, SRIO ports or whatever can be added successively if required.</p>
      <p class="DESC">Click on the images for higher resolution:</p>
      <table cellspacing="2" cellpadding="2" width="640">
       <tr>
         <td><a href="mbhp/mbhp_core_lpc17_miniproto1.jpg"><img src="mbhp/mbhp_core_lpc17_miniproto1.jpg" width="320" border="0" alt=""></a></td>
         <td><a href="mbhp/mbhp_core_lpc17_miniproto2.jpg"><img src="mbhp/mbhp_core_lpc17_miniproto2.jpg" width="320" border="0" alt=""></a></td>
       </tr>
     </table>
  </dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide for the complete MBHP_CORE_LPC17 module</h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2">
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_2.jpg" width="280" height="238" border="0" alt="It's always a good idea to start with the smallest components to simplify mounting."></td>
      <td class="TABCOLOR2">It's always a good idea to start with the smallest components to simplify mounting.<br>
So, start with the resistors and diodes:
<ul class="CL">
<li>R7, R8, R9, R10 = 2.2k
</li><li>R11, R13, R18, R23 = 1k
</li><li>R12 = 10k
</li><li>R19, R24 = 4.7k
</li><li>R20, R25 = 220
</li><li>R21, R22, R26, R27 = 47
</li><li>D1, D2, D3 = 1N4148 (polarity! Check the black ring!)
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_3.jpg" width="280" height="239" border="0" alt="Continue with the resistor arrays."></td>
      <td class="TABCOLOR2">Continue with the resistor arrays.<br>
Take care that they are "polarised"! The dot marks the common pin which has to be soldered into the appr. square pad of the PCB:
<ul class="CL">
<li>R2 = 4x10k
</li><li>R33 = 4x1k
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_4.jpg" width="280" height="235" border="0" alt="Now solder the caps."></td>
      <td class="TABCOLOR2">Now solder the caps.<br>
Pay attention for the polarity of the El.Caps! The positive leg of an El.Cap is longer than the negative leg. The negative leg is also marked on the cap case. Put the positive into the pad which is marked with "+".
<ul class="CL">
<li>C11, C13, C14, C15 = 100 nF
</li><li>C10 = 47 uF (El.Cap - polarity! Plus leg shows to border)
</li><li>C12 = 100 uF (El.Cap - polarity! Plus leg shows to border)
</li><li>C9 = 330 nF
</li><li>C8 = 2200 uF (El.Cap - polarity! Plus leg shows to border)
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_5.jpg" width="280" height="231" border="0" alt="Solder the special components: T1 = BC337 (polarity!) P1, P2 = 10k Pots IC6 = 7805 (polarity! see picture) IC7 = LF33..."></td>
      <td class="TABCOLOR2">Solder the special components:
<ul class="CL">
<li>T1 = BC337 (polarity!)
</li><li>P1, P2 = 10k Pots
</li><li>IC6 = 7805 (polarity! see picture)
</li><li>IC7 = LF33 (polarity! see picture)
</li><li>X1 = rectifier (polarity!)
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_6.jpg" width="280" height="231" border="0" alt="And add IC sockets and jumpers: IC1, IC2, IC4, IC5 sockets J17, J15_S, J27 jumpers J1, J2, J4A, J4B, J18 sockets USB socket"></td>
      <td class="TABCOLOR2">And add IC sockets and jumpers:
<ul class="CL">
<li>IC1, IC2, IC4, IC5 sockets
</li><li>J17, J15_S, J27 jumpers
</li><li>J1, J2, J4A, J4B, J18 sockets
</li><li>USB socket
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_7.jpg" width="280" height="223" border="0" alt="Optional step: before continuing, it makes sense to do a basic voltage check: plug in the USB cable, and mount the &quot;USB..."></td>
      <td class="TABCOLOR2">Optional step: before continuing, it makes sense to do a basic voltage check: plug in the USB cable, and mount the "USB Power" jumper on J17. Thereafter you should measure ca. 3.3V between GND (lower left corner in this picture) and the 3v3 (lower right corner) supply pins to the LPCXPRESSO module.<br>
Note that USB Power Jumper J17 <b>has to be removed</b> when the core is supplied externally via J1!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_8.jpg" width="280" height="247" border="0" alt="Add the remaining sockets: 2x5 pin sockets J5A, J5B, J19, J8/9, J16, J10 2x8 pin sockets J15A and J15B 2x10 pin socket J3..."></td>
      <td class="TABCOLOR2">Add the remaining sockets:
<ul class="CL">
<li>2x5 pin sockets J5A, J5B, J19, J8/9, J16, J10
</li><li>2x8 pin sockets J15A and J15B
</li><li>2x10 pin socket J3 (optional for JTAG)
</li><li>4 MIDI Sockets
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_8_sockets.jpg" width="280" height="249" border="0" alt="And the optional female (or male) sockets for the LPCXPRESSO module if you want (see also the &quot;making the LPCXPRESSO..."></td>
      <td class="TABCOLOR2">And the optional female (or male) sockets for the LPCXPRESSO module if you want (see also the "making the LPCXPRESSO module removable" topic below).
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_lpc17_9.jpg" width="280" height="244" border="0" alt="Plug the LPCXPRESSO into the board and solder all pins."></td>
      <td class="TABCOLOR2">Plug the LPCXPRESSO into the board and solder all pins.<br>
Finally plug the ICs into the sockets:
<ul class="CL">
<li>IC1 = 74HCT541
</li><li>IC2 = 74HCT595 if LCD should be supplied at 5V, otherwise 74HC595 for 3.3V option<br>
Note: 74HCT595 not available at Reichelt - take 74HC595 instead, it will work properly anyhow!
</li><li>IC4, IC5 = 6N138
</li></ul>
      </td>
    </tr>
    <tr>
      <td class="TABCOLOR2" colspan="2">
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_lpc17_prepare_withlink.jpg"><img src="mbhp/mbhp_core_lpc17_prepare_withlink.jpg" width="280" border="0" alt="If you decided not to separate the LPC-Link from the LPCXpresso module, it's mandatory to cut the 3.3V line from the two..."></a></td>
      <td class="TABCOLOR2">
        If you decided not to separate the LPC-Link from the LPCXpresso module, it's mandatory to cut the 3.3V line from the two parts!<br>
        <b>As long as the 3.3V is connected to the LPCXpresso, the core module won't boot!!!</b><br>
        You could use a knife or a screwdriver to do this. Note that the 8-pin SIL header and the JTAG socket don't have to be stuffed as well if the LPC-Link is available. On the other hand you don't need to remove them to get the core module working!<br>
      (click on picture to enlarge)
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_lpc17_10.jpg" target="_blank"><img src="mbhp/mbhp_core_lpc17_10.jpg" width="280" border="0" alt="Since the LPCXPRESSO module doesn't provide dedicated pins for the two Ethernet Socket LEDs, you have to solder them..."></a></td>
      <td class="TABCOLOR2">Since the LPCXPRESSO module doesn't provide dedicated pins for the two Ethernet Socket LEDs, you have to solder them directly from the appr. on-board SMD LEDs to J26 of the core module with two wires (click on picture to enlarge).<br>
                <br>
                DONE! :-)
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Hint: making the LPCXPRESSO module removable</h2>
  <dd>
  <p class="INFO">Ilmenator demonstrates in <a href="https://midibox.org/forums/topic/15892-lpc17xx-socket-connection-to-mbhp32-core-board" target="_blank">this forum posting</a> how you can make the LPCXPRESSO module removable by using female sockets. Unfortunately it's hard to get perfectly matching female sockets with at least 27 pins, and the 20-pin sockets available at Reichelt are slightly too long. Therefore some file work is required to combine multiple sockets.</p>
  <p class="INFO">Using sockets for the LPCXPRESSO module is recommended, but not required if you are sure what you are doing.</p>
  <p class="INFO">It's also up to you if you prefer to use these female sockets for the LPCXPRESSO module, or for the MBHP_CORE_LPC17 module. Since female sockets are more expensive, you have to consider if you would like to use the LPCXPRESSO module on multiple boards, or if you want to get the possibility to replace the LPCXPRESSO module by another (pin compatible) one in future.
  </p></dd>
</dt></dl>

<dl>
  <dt><h2>  Special Guide: Connecting a 2x20 (or 2x40) LCD</h2></dt>
  <dd>
  <p class="INFO">The pinning of the 2x8 LCD connectors J15A and J15B is mirrored to simplify the cabling of common 2x20 and 2x40 displays (and partly due to historical reasons - it's originated from the so called "UltraPCB").<br>
Note also that in difference to the MBHP_CORE_STM32 module, the J15 ports have been rotated by 180 degrees! But the polarity is the same, which means that you can re-use the LCD cables which you made for the MBHP_CORE_STM32 module.<br>
J15 Pin 1 (labeled with Vs) goes to Pin 1 of the LCD (normaly named "Vss").<br>
Following pictures illustrate the orientation of the IDC connectors:
</p><p></p><div><img src="mbhp/mbhp_core_lpc17_lcd1.jpg" width="550" height="403"></div>
<p></p><div><img src="mbhp/mbhp_core_lpc17_lcd2.jpg" width="550" height="403"></div>
<p class="DESC">See also <a href="mbhp/mbhp_lcd_2x20_mios32.pdf">this schematic</a>.
  </p></dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">A big thank-you goes to <a href="http://www.exodusamps.com" target="_blank">Sebastian Kulik</a>, who pushed me to evaluate a new microcontroller and who created the layout. He used <a href="https://www.altium.com/" target="_blank">Altium Designer</a> for this task and wants to thank the company for the very friendly support.</p><p>
  </p></dd>
</dl>

<!-- FOOTER -->
