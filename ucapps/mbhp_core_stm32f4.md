<!-- HEADER 3 MBHP_CORE_STM32F4 Module -->

# MIDIbox Hardware Platform, CORE_STM32F4 Module

<div><img src="mbhp/mbhp_core_stm32f4.jpg" width="550" height="324"></div>

MBHP_CORE_STM32F4 is the successor of the [MBHP_CORE_STM32](mbhp_core_stm32.html) module, and an alternative solution to the [MBHP_CORE_LPC17](mbhp_core_lpc17.html) module.

Main features of the <a href="http://www.st.com/web/catalog/tools/FM116/SC959/SS1532/PF252419" target="_blank">STM32F407G-DISC1</a> based MBHP_CORE_STM32F4 module:
- 1MB Flash and 192k RAM (significantly more than previous core modules)
- The STM32F407G-DISC1 evaluation board is available for 15 EUR at <a href="https://mouser.com/Search/Refine.aspx?Keyword=STM32F407G-DISC" target="_blank">Mouser</a>, 17 EUR at <a href="https://www.watterott.com/de/STM32F4Discovery" target="_blank">Watterott</a> (Germany), 11 GBP at <a href="https://uk.farnell.com/stmicroelectronics/stm32f407g-disc1/dev-brd-stm32f407vg-foundation/dp/2506840?ost=stm32f407g-disc&selectedCategoryId=&categoryName=All+Categories&categoryNameResp=All%2BCategories" target="_blank">Farnell</a> (GB) - an meanwhile even at <a href="https://www.amazon.de/s/ref=nb_sb_noss_1?__mk_de_DE=ÅMÅŽÕÑ&url=search-alias%3Daps&field-keywords=stm32f407g-disc1" target="_blank">Amazon</a>!\
  It will be attached on the MBHP_CORE_STM32F4 PCB, but can also be used standalone for mini applications which only require USB MIDI and a small number of IOs or the Audio DAC.
- Easily available for private persons in small quantities and no SMD soldering skills required
- ARM Cortex-M4 CPU is widely supported by the GNU toolchain, accordingly source code can be compiled under Windows/Linux/MacOS w/o spending money for an expensive ARM compiler
- increased performance compared to STM32F1xx and LPC17xx because of the higher frequency (168 MHz)
- the enhanced instruction set with DSP operations makes Cortex-M4 very interesting for audio applications (e.g. Synths and Fx)
- MIOS32 applications are typically running more than 2..3 times faster than on STM32F103RE @72 MHz, and ca. 50% faster than on a LPC1769 @120 MHz
- Very useful integrated peripherals for MIDI and Synthesizer applications, such as UART, SPI, I2C, USB, CAN, Timers, ADC, DAC
- The USB OTG (Micro-USB) socket supports MIDI Host, which means that it's possible to connect a USB MIDI Keyboard or Synth (see also <a href="https://forum.midibox.org/t/usb-host-support-for-mbhp-core-stm32f4/18441" target="_blank">this forum article</a>)
- The on-board Audio DAC predestinates this module for synthesizer projects - it could even be used standalone without the MBHP_CORE_STM32F4 breakout board for this purpose.
- in distance to STM32F103RE, CAN and USB can be used in parallel
- It's easy to interface external components like [SD Cards](mbhp_sdcard.html) and [MBHP_ETH](mbhp_eth.html)
- STM32F4xx is supplied at 3V, but 5V tolerant inputs allow to access all existing MBHP modules without additional hardware.
- Performance boost by using the DMA for background operations, such as scanning DIN/DOUT modules, analog inputs but also I2S transfers (Audio Output) w/o loading the CPU
- Supported by a free available Realtime Operating System: <a href="https://www.freertos.org" target="_blank">FreeRTOS</a>
- no external flash programmer required, ST-LINK/V2 is part of the STM32F407G-DISC1 board to program the MIOS32 bootloader into a "virgin" device
- Fast upload of application code via USB MIDI (ca. 50kb/s) - thanks to the [MIOS32 Bootloader](mios32_bootstrap_newbies.html)

Ok, enough praises for this nice toy. Here a list of issues/imperfections that I don't really like:
- ADCs cannot be supplied at 5V, 3.3V is the limit, and the STM32F407G-DISC1 board uses an even lower voltage (3V). This decreases the signal/noise ratio. The [MBHP_AINSER64](mbhp_ainser64.html) and [MBHP_AINSER8](mbhp_ainser8.html) module helps to overcome this by using an external 5V ADC.
- Pin mapping suboptimal in some cases. E.g., the outputs of the integrated DAC (not the on-board Audio-DAC) overlay SPI1 pins. However, one DAC channel has been freed up with the small drawback that SPI1 can't be used in slave mode.\
  The IO pins of the SDIO peripheral (high speed SD Card access) conflicts with the on-board Audio DAC, so that it can't be used.\
  Although the chip contains 6 UARTs, only 4 RX and TX pins could be found for MIDI IN/OUT. IN3/OUT3 even have to use two different UARTs.
- No on-board Ethernet PHY
- No PHY for the second USB peripheral - would be nice to have, e.g. to support USB MIDI device and host (e.g. for the connection of a USB MIDI Keyboard), USB Memory Sticks or even a USB harddisk in parallel.

However, although some of these limitations are really annoying, the STM32F4 based solution is currently the best choice for future MIDIbox projects. It beats the [LPC1769](mbhp_core_lpc17.html) performance, flash/RAM resources and feature-wise. :-) Only drawback is the missing ethernet interface, but as long as only [OSC](midibox_osc.html) messages should be sent and received, the external [MBHP_ETH](mbhp_eth.html) module might be sufficient.
<dl>
  <dt><h2>  Installing the MIOS32 Bootloader </h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2" width="640">
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_prog.jpg" width="280" border="0" alt="The STM32F407G-DISC1 board is equipped with an on-board debugger (right side) which is called ST-LINK/V2."></td>
      <td class="TABCOLOR2">The STM32F407G-DISC1 board is equipped with an on-board debugger (right side) which is called ST-LINK/V2. It has to be connected via a Mini-USB cable to your PC, and allows to program the flash of the target device (the STM32F407VE chip).<br>
      We use ST-LINK to install the MIOS32 Bootloader, so that a MIOS32 application can be flashed via USB-MIDI later with the Micro-USB connector at the left side. This approach will allow you to update an application on-the-fly without the need for a second USB port on your MIDIbox, it's even faster than via ST-LINK, and it will work under MacOS and Linux as well by using <a href="mios_studio.html">MIOS Studio</a> instead of the Windows propritary ST-LINK utility.! :-)
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_prog_win.png" width="280" border="0" alt="STM provides a Windows tool for ST-LINK/V2 which can be downloaded from this webpage."></td>
      <td class="TABCOLOR2">STM provides a Windows tool for ST-LINK/V2 which can be downloaded from <a href="http://www.st.com/web/catalog/tools/FM146/CL1984/SC724/SS1677/PF251168" target="_blank">this webpage</a>. You should also download the Windows driver, and install it before starting the ST-Link utility.<br>
Linux and Mac Users could run the ST-LINK utility on a virtual machine like <a href="https://www.virtualbox.org" target="_blank">VirtualBox</a> (this is what I did). Alternatively, they could try alternative debugging tools like <a href="https://openocd.sourceforge.net" target="_blank">OpenOCD</a> or <a href="https://code.google.com/p/qstlink2/" target="_blank">qstlink2</a>. However, using the "official" utility is the most simple solution, especially because it's ready-to-go (no compile orgies, no hunting for missing libraries, etc...).<br>
You only need to install the MIOS32 bootloader once, thereafter you can continue with the platform independent <a href="mios_studio.html">MIOS Studio</a>!
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_stm32f4_prog_win1.png"><img src="mbhp/mbhp_core_stm32f4_prog_win1.png" width="280" border="0" alt="After the STM32F407G-DISC1 board has been connected to your PC, the driver has been installed, and the ST-LINK utility has..."></a></td>
      <td class="TABCOLOR2">After the STM32F407G-DISC1 board has been connected to your PC, the driver has been installed, and the ST-LINK utility has been opened, try to connect to the ST-LINK by pushing the appr. button.
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_stm32f4_prog_win2.png"><img src="mbhp/mbhp_core_stm32f4_prog_win2.png" width="280" border="0" alt="The target device should be displayed."></a></td>
      <td class="TABCOLOR2">The target device should be displayed.
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_stm32f4_prog_win3.png"><img src="mbhp/mbhp_core_stm32f4_prog_win3.png" width="280" border="0" alt="Click on the small &quot;Program and Verify&quot; icon."></a></td>
      <td class="TABCOLOR2">Click on the small "Program and Verify" icon. Click on the "Browse" button and search for the project.hex binary of the STM32F407G-DISC1 directory which comes with the <a href="mios32_download.html">MIOS32 Bootloader</a> application.
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_stm32f4_prog_win4.png"><img src="mbhp/mbhp_core_stm32f4_prog_win4.png" width="280" border="0" alt="The success message should show up after the programming procedure."></a></td>
      <td class="TABCOLOR2">The success message should show up after the programming procedure.
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_stm32f4_prog_led.jpg"><img src="mbhp/mbhp_core_stm32f4_prog_led.jpg" width="280" border="0" alt="Finally press the (black) Reset button on the STM32F407G-DISC1 board."></a></td>
      <td class="TABCOLOR2">Finally press the (black) Reset button on the STM32F407G-DISC1 board. The green status LED should flash two times (effect via PWM modulation) - the MIOS32 bootloader is up and running!
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_stm32f4_2usb.jpg"><img src="mbhp/mbhp_core_stm32f4_2usb.jpg" width="280" border="0" alt="The bootloader doesn't work through the USB port of ST-LINK."></a></td>
      <td class="TABCOLOR2">The bootloader doesn't work through the USB port of ST-LINK. Instead, a second USB cable has to be connected to the Micro-USB socket at the left side of the board!<br>
        After the cable has been plugged in, wait until your operating system has found the interface and installed the legacy USB MIDI driver (typically works immediately under MacOS and Linux, but could take several seconds under Windows).<br>
        <a href="mios32_bootstrap_newbies.html">More informations about the bootloader can be found here</a>.
      </td>
    </tr>
    <tr>
      <td><a href="mbhp/mbhp_core_stm32f4_prog_miosstudio.png"><img src="mbhp/mbhp_core_stm32f4_prog_miosstudio.png" width="280" border="0" alt="Now start MIOS Studio, select the correct MIDI IN and OUT ports (called &quot;MIOS32&quot; or &quot;MIOS32 Bootloader&quot;)."></a></td>
      <td class="TABCOLOR2">
        Now start <a href="mios_studio.html">MIOS Studio</a>, select the correct MIDI IN and OUT ports (called "MIOS32" or "MIOS32 Bootloader"). MIOS Studio should be able to query the device parameters as shown at the left picture.
      </td>
    </tr>
  </table></dd>
  </dd>
</dl>

<dl>
  <dt><h2>  Required Firmware Update for newer board version </h2></dt>
  <p class="INFO">Newer board versions marked with <b>MB997D</b> require a firmware update for STM Link, so that the microcontroller can boot with Micro USB power supply instead of the ST-Link connector. This update can be done with the ST Link Utility:</p>
<p></p><div><a href=""><img src="mbhp/st_link_firmware_update.png" width="347" height="112"></a></div>
</dl>

<dl>
  <dt><h2>  Using the STM32F407G-DISC1 Board standalone </h2></dt>
  <p class="INFO">You've probably already noticed, that the board is powered via the ST-LINK connector CN1, and not via the USB connector CN5 which is used for USB-MIDI. This can be changed by bridging the PA9 pin to the 5V input with a short cable:<br>
</p><p></p><div><img src="mbhp/mbhp_core_stm32f4_standalone.jpg" width="550" height="382"></div>
<p class="INFO">In addition, it makes sense to mount dual row pin headers at the bottom of the PCB for P1 and P2:<br>
</p><p></p><div><img src="mbhp/mbhp_core_stm32f4_headers.jpg" width="550" height="327"></div>
<p class="INFO">Two 2x25 SIL headers are required (e.g. Reichelt order number: <a href="https://www.reichelt.de/index.html?ACTION=3;ARTICLE=19494;SEARCH=SL%202X25G%202,54" target="_blank">SL 2X25G 2,54</a>). The usage of such headers has the advantage, that later you can plug the STM32F407G-DISC1 board on the MBHP_CORE_STM32F4 module into the corresponding female sockets - and that you can remove it, e.g. to plug it into another MBHP_CORE_STM32F4 module.
</p><p></p><div><img src="mbhp/mbhp_core_stm32f4_fheaders.jpg" width="550" height="338"></div>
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
      <td class="TABCOLOR2"><i>MBHP_CORE_STM32F4_V1</i></td>
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_stm32f4.pdf">mbhp_core_stm32f4.pdf</a></td>
      <td class="TABCOLOR2" colspan="1">under construction</td>
      <td class="TABCOLOR2" colspan="1"><a href="mbhp/mbhp_core_stm32f4_0.jpg">mbhp_core_stm32f4_0.jpg</a></td>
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
      <td class="TABCOLOR2"><a href="mbhp/mbhp_core_stm32f4_orderlist.txt">mbhp_core_stm32f4_orderlist.txt</a></td>
      <td class="TABCOLOR2">1k</td>
      <td class="TABCOLOR2"><a href="https://www.reichelt.de/" target="_blank">Reichelt</a> orderlist</td>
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
      <td class="TABCOLOR2">J17</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">This jumper enables power supply via USB (it connects PA9 with 5V, the same as recommended for the standalone version above). Before closing the jumper, ensure that any other supply sources (e.g. at J2) are removed to avoid shorts or backcurrents to your PC!</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">Micro-USB</td>
      <td class="TABCOLOR2">6</td>
      <td class="TABCOLOR2">Alternatively the core module can be supplied via USB (prefered solution).<br>
Once multiple LEDs and/or backlit LCDs are connected to the core module, it's recommended to use a "selfpowered" USB Hub like <a href="https://www.reichelt.de/USB-Hubs/MAXXTRO-MX-UAP/index.html?;ACTION=3;LA=444;GROUP=EU3;GROUPID=4831;ARTICLE=99781;START=0;SORT=artnr;OFFSET=16;SID=11TVLbZ38AAAIAAG9MIgIec1e46ae3eb4fc2fe4e011f269170227" target="_blank">this one from Reichelt</a>. Advantage: it has a power-switch!<br>
Using a hub has another advantage: it can be used to power multiple core modules even when no PC is available - this saves you from buying dedicated PSUs (therefore powering via J1 is obsolete).<br>
The USB port provides the "MIDI USB" protocol by default, which works more than 50..100 times faster than a common MIDI IN/OUT connection. Also protocols like "Mass Storage Device" (MSD) to access a SD Card directly from a computer are provided by most MIOS32 based firmwares.<br>
Applications can be updated quickly via USB port as <a href="mios32_bootstrap_newbies.html">explained here</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J2</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2"><b>When used as +5V output:</b> to supply modules which are not connected to a Jxx port which already provides a 5V output. Note that the 7805 gets very hot when it delivers currents above 500 mA. Maximum current drain is 1A!<br>
      <b>When used as +5V input: </b> for supplying the core from an external stabilized Power Supply Unit (PSU).</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J4A<br>J4B</td>
      <td class="TABCOLOR2">4</td>
      <td class="TABCOLOR2">Two IIC ports. Interface to <a href="mbhp_bankstick.html">BankSticks</a> or to MBHP_IIC_* modules like <a href="mbhp_iic_midi.html">MBHP_IIC_MIDI</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J5a/b</td>
      <td class="TABCOLOR2">2*10</td>
      <td class="TABCOLOR2">Analog sources (like pots) can be connected to this port (8 pots maximum). If more analog pins should be scanned, please use the <a href="mbhp_ainser64.html">MBHP_AINSER64</a> module! There are also some application which use this pin as digital in- or output (mostly described in README.txt file).<br>
Alternatively J5 pins can also be used as digital input and/or output pins (MIOS32_BOARD_J5_*, see tutorial applications).
And J5B.A6 (MIDI IN3) and J5B.A7 (MIDI OUT3) provide an alternative MIDI IO port as well if "#define MIOS32_UART_NUM 3" has been added to the mios32_config.h file (defines the number of UART ports).</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J8/J9</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">DMA driven SPI port which works at 5V level. J8 is the interface to the <a href="mbhp_dout.html">DOUT module</a> chain, whereas J9 is the interface to the <a href="mbhp_din.html">DIN module</a> chain.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J11E</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">This port provides four MIDI IOs at ca. 5V level (the pin is configured in open-drain mode, so that a resistor connected between the MOx pins and 5V can pull the output level to 3V or 5V. Normally this pull-up resistor is not required if an opto coupler is used at the receiver side)<br>
  Interface to the <a href="mbhp_midi_io.html">MBHP_MIDI_IO</a> breakout board.</td>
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
      <td class="TABCOLOR2">DMA driven SPI port at 3.3V level for <a href="mbhp_sdcard.html">SD Card</a> and <a href="mbhp_eth.html">MBHP_ETH</a>, and additional fast serial interfaces in future. Two chip select lines are available, additional chip selects could be provided by other free pins.<br>
Note: the MBHP_CORE_STM32F4 module has an on-board SD Card Socket, which is directly connected to J16!
</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J18</td>
      <td class="TABCOLOR2">2</td>
      <td class="TABCOLOR2">CAN interface at TTL level as used by <a href="midibox_network.html">MBNet</a>.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J19</td>
      <td class="TABCOLOR2">8</td>
      <td class="TABCOLOR2">SPI interface to application specific module extensions at 5V level like the <a href="mbhp_ainser8.html">AINSER8</a>, <a href="mbhp_ainser64.html">AINSER64</a> and <a href="mbhp_aout.html">AOUT</a> module. Two chip select lines are available, additional select lines can be taken from free pins.</td>
    </tr>
    <tr>
      <td class="TABCOLOR2">J10A<br>J10B</td>
      <td class="TABCOLOR2">10</td>
      <td class="TABCOLOR2">General purpose IO ports with 8 pins each, accessible via MIOS32_BOARD_J10* functions. J10A is mostly used for the "Standard Control Surface" (SCS, see the appr. tutorial application and <a href="mbhp/mbhp_scs_for_j10.pdf">this schematic</a>) to connect buttons and encoders without the need for a DIN Shift Register.</td>
    </tr>
  </table></dd>
</dl>

<dl>
  <dt><h2>  Soldering Guide</h2></dt>
  <dd>
  <dd><table cellspacing="2" cellpadding="2">
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_1.jpg" width="280" height="208" border="0" alt="It's always a good idea to start with the smallest components to simplify mounting."></td>
      <td class="TABCOLOR2">It's always a good idea to start with the smallest components to simplify mounting.<br>
So, start with the resistors and diodes:
<ul class="CL">
<li>R7a, R7b, R8a, R8b: 2.2k
</li><li>R11, R13: 1k
</li><li>R12: 10k
</li><li>R33: 4x1k resistor array (polarity!)
</li><li>D1: 1N4148 (polarity!)
<ul>
      </ul></li></ul></td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_2.jpg" width="280" height="207" border="0" alt="Continue with caps, transistor and trimpots: C14, C15 = 100 nF ceramic caps T1: BC337 transistor P1, P2: 10k trimpots"></td>
      <td class="TABCOLOR2">Continue with caps, transistor and trimpots:
<ul class="CL">
<li>C14, C15 = 100 nF ceramic caps
</li><li>T1: BC337 transistor
</li><li>P1, P2: 10k trimpots
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_3.jpg" width="280" height="213" border="0" alt="Mount the IC sockets and DIL headers: IC1: 20 pin socket IC2: 16 pin socket 10 2x5 DIL headers 2 2x8 DIL headers"></td>
      <td class="TABCOLOR2">Mount the IC sockets and DIL headers:
<ul class="CL">
<li>IC1: 20 pin socket
</li><li>IC2: 16 pin socket
</li><li>10 2x5 DIL headers
</li><li>2 2x8 DIL headers
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_4.jpg" width="280" height="211" border="0" alt="And then the remaining headers: 2 2x25 female SIL headers for the STM32F407G-DISC1 module 3 1x2 male SIL header 1 1x3 male..."></td>
      <td class="TABCOLOR2">And then the remaining headers:
<ul class="CL">
<li>2 2x25 female SIL headers for the STM32F407G-DISC1 module
</li><li>3 1x2 male SIL header
</li><li>1 1x3 male SIL header
</li><li>2 jumpers stuffed on J17 (USB PWR) and J15_S to select the LCD voltage (5V or 3.3V)
</li><li>SD Card socket
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_5.jpg" width="280" height="196" border="0" alt="And finally put the ICs, and then the STM32F407G-DISC1 module into the sockets: IC1: 74HCT541 IC2: 74HC595 STM32F407G-DISC1"></td>
      <td class="TABCOLOR2">And finally put the ICs, and then the STM32F407G-DISC1 module into the sockets:
<ul class="CL">
<li>IC1: 74HCT541
</li><li>IC2: 74HC595
</li><li>STM32F407G-DISC1
</li></ul>
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_6.jpg" width="280" height="160" border="0" alt="The bootloader can be installed on the STM32F4 chip by connecting a Mini-USB cable at the right side of the module (see also..."></td>
      <td class="TABCOLOR2">The bootloader can be installed on the STM32F4 chip by connecting a Mini-USB cable at the right side of the module (see also description in the "Installing the MIOS32 Bootloader" section of this page) - this only has to be done once, thereafter updates are possible via MIOS Studio. This Mini-USB socket can't be used for USB MIDI based connections!
      </td>
    </tr>
    <tr>
      <td><img src="mbhp/mbhp_core_stm32f4_7.jpg" width="280" height="152" border="0" alt="Applications (and bootloader updates) can be installed via MIOS Studio by connecting a Micro-USB cable at the left side of..."></td>
      <td class="TABCOLOR2">Applications (and bootloader updates) can be installed via MIOS Studio by connecting a Micro-USB cable at the left side of the module. This USB port is also used for common USB MIDI connections.
      </td>
    </tr>
  </table></dd>
  </dd>
<p></p><div><img src="mbhp/mbhp_midi_io_chain.jpg" width="550" height="174"></div>
<p class="DESC">
In order to add up to 4 MIDI IN and OUT ports, you will need one or two MBHP_MIDI_IO modules. Please <a href="mbhp_midi_io.html">follow this page</a>.
</p>
</dl>

<dl>
  <dt><h2>  Special Guide: Connecting a 2x40 (or 2x20) LCD</h2></dt>
  <dd>
  <p class="INFO">The pinning of the 2x8 LCD connectors J15A and J15B is mirrored to simplify the cabling of common 2x20 and 2x40 displays (and partly due to historical reasons - it's originated from the so called "UltraPCB").<br>
J15 Pin 1 (labeled with Vs) goes to Pin 1 of the LCD (normaly named "Vss").<br>
Following picture illustrates the orientation of the IDC connectors:
</p><p></p><div><img src="mbhp/mbhp_core_stm32f4_lcd_connection.jpg" width="550" height="412"></div>
<p class="DESC">See also <a href="mbhp/mbhp_lcd_2x20_mios32.pdf">this schematic</a>.
</p><p class="DESC">You should be able to change the contrast of the LCD with the contrast pot. If the lumination pot changes the contrast instead, the orientation of the IDC connectors is not correct (rotated by 180 degrees).
  </p></dd>
</dl>

<dl>
  <dt><h2>  Credits </h2></dt>
  <dd><p class="DESC">Thanks to Tim aka. SmashTV for creating the PCB layout. PCBs are available in <a href="https://modularaddict.com/manufacturer/midibox" target="_blank">Modular Addict's MIDIbox Shop</a>.</p><p>
  </p></dd>
</dl>

<!-- FOOTER -->
